
from pathlib import Path
import re
import pymupdf
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("agri-advisor")

BASE_DIR = Path(__file__).resolve().parent
DOCUMENTS_DIR = BASE_DIR / "documents"


def load_documents():
    documents = []

    if not DOCUMENTS_DIR.exists():
        return documents

    for file_path in DOCUMENTS_DIR.iterdir():
        try:
            if file_path.suffix.lower() == ".pdf":
                with pymupdf.open(file_path) as pdf:
                    for page_number, page in enumerate(pdf):
                        text = page.get_text().strip()
                        if text:
                            documents.append({
                                "filename": file_path.name,
                                "page": page_number + 1,
                                "text": text
                            })

            elif file_path.suffix.lower() in [".txt", ".md"]:
                text = file_path.read_text(
                    encoding="utf-8", errors="replace"
                ).strip()

                if text:
                    documents.append({
                        "filename": file_path.name,
                        "page": 1,
                        "text": text
                    })

        except Exception as error:
            print(f"Could not read {file_path.name}: {error}")

    return documents


@mcp.tool()
def lookup_guidance(query: str, top_k: int = 5) -> str:
    """Search agriculture documents and return matching passages."""

    if not isinstance(query, str) or not query.strip():
        return "Please enter a search query."

    if not isinstance(top_k, int) or isinstance(top_k, bool):
        return "top_k must be a whole number."

    if not 1 <= top_k <= 10:
        return "top_k must be between 1 and 10."

    documents = load_documents()

    if not documents:
        return "No readable documents found."

    query_words = set(re.findall(r"\w+", query.lower()))
    scored = []

    for document in documents:
        words = set(re.findall(r"\w+", document["text"].lower()))
        score = len(query_words.intersection(words))

        if score:
            scored.append((score, document))

    scored.sort(key=lambda item: item[0], reverse=True)

    if not scored:
        return "No matching information found."

    results = []

    for score, document in scored[:top_k]:
        results.append(
            f"[Source: {document['filename']}, "
            f"Page: {document['page']}]\n"
            f"{document['text'][:1200]}"
        )

    return "\n\n".join(results)


@mcp.tool()
def list_agriculture_documents() -> str:
    """List all available agriculture documents."""

    if not DOCUMENTS_DIR.exists():
        return "Documents folder does not exist."

    filenames = sorted(
        file.name
        for file in DOCUMENTS_DIR.iterdir()
        if file.is_file()
        and file.suffix.lower() in [".pdf", ".txt", ".md"]
    )

    if not filenames:
        return "No agriculture documents available."

    return "Available documents:\n" + "\n".join(filenames)


@mcp.tool()
def read_agriculture_document(filename: str) -> str:
    """Read a specific agriculture document by its filename."""

    if not isinstance(filename, str) or not filename.strip():
        return "Please provide a filename."

    safe_name = Path(filename).name

    if safe_name != filename or safe_name in [".", ".."]:
        return "Invalid filename."

    file_path = DOCUMENTS_DIR / safe_name

    if not file_path.is_file():
        return "Document not found."

    if file_path.suffix.lower() not in [".pdf", ".txt", ".md"]:
        return "Unsupported document format."

    try:
        if file_path.suffix.lower() == ".pdf":
            with pymupdf.open(file_path) as pdf:
                content = "\n".join(
                    page.get_text() for page in pdf
                )
        else:
            content = file_path.read_text(
                encoding="utf-8", errors="replace"
            )

        return content[:8000] if content.strip() else "Document is empty."

    except Exception as error:
        return f"Could not read document: {type(error).__name__}: {error}"


@mcp.resource("docs://list")
def list_documents() -> str:
    """List agriculture documents as an MCP resource."""

    return list_agriculture_documents()


if __name__ == "__main__":
    mcp.run(transport="stdio")
