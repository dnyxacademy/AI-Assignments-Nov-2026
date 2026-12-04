"""Build the persistent Chroma collection from PDFs already collected for Week 3.

Usage:
  python ingest_pdfs.py --input-dir data/documents --db-dir chroma_db
Do not commit source PDFs unless their licences explicitly permit redistribution.
"""
import argparse
from pathlib import Path
import fitz
import chromadb
from sentence_transformers import SentenceTransformer

def extract_pdf(path: Path) -> str:
    doc=fitz.open(path)
    return "\n".join(page.get_text("text") for page in doc)

def chunk_text(text, size=500, overlap=50):
    chunks=[]
    step=size-overlap
    for start in range(0,len(text),step):
        chunk=text[start:start+size].strip()
        if chunk:
            chunks.append(chunk)
    return chunks

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--input-dir",default="data/documents")
    parser.add_argument("--db-dir",default="chroma_db")
    parser.add_argument("--collection",default="agriculture_knowledge")
    args=parser.parse_args()
    paths=sorted(Path(args.input_dir).glob("*.pdf"))
    if len(paths)<1:
        raise SystemExit(f"No PDFs found in {args.input_dir}. Copy your Week 3 PDFs there first.")
    model=SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    client=chromadb.PersistentClient(path=args.db_dir)
    try: client.delete_collection(args.collection)
    except Exception: pass
    collection=client.create_collection(args.collection,metadata={"hnsw:space":"cosine"})
    ids=[]; docs=[]; metas=[]
    for path in paths:
        text=extract_pdf(path)
        for i,chunk in enumerate(chunk_text(text)):
            ids.append(f"{path.stem}_{i}")
            docs.append(chunk)
            metas.append({"filename":path.name,"chunk_number":i})
    if not docs:
        raise SystemExit("PDF text extraction produced no chunks. OCR scanned PDFs as in Week 3.")
    vectors=model.encode(docs,batch_size=32,show_progress_bar=True,normalize_embeddings=True).tolist()
    for start in range(0,len(docs),500):
        end=start+500
        collection.upsert(ids=ids[start:end],documents=docs[start:end],
                          metadatas=metas[start:end],embeddings=vectors[start:end])
    print(f"Indexed {len(paths)} PDFs and {len(docs)} chunks into {args.db_dir}/{args.collection}")

if __name__=="__main__":
    main()
