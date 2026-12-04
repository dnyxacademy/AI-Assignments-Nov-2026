import os
import zipfile
import subprocess
from pathlib import Path

from huggingface_hub import hf_hub_download

index_dir = Path(os.getenv("CHROMA_PATH", "./chroma_db")).resolve()
marker = index_dir / ".index_ready"

if not marker.exists():
    print("Downloading private ChromaDB index...", flush=True)

    archive = hf_hub_download(
        repo_id=os.environ["HF_DATASET_REPO"],
        filename=os.getenv("HF_ARCHIVE_FILENAME", "chroma_db_deploy.zip"),
        repo_type="dataset",
        token=os.environ["HF_TOKEN"],
    )

    index_dir.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(archive, "r") as zf:
        for member in zf.infolist():
            target = (index_dir / member.filename).resolve()
            if not target.is_relative_to(index_dir):
                raise RuntimeError("Unsafe path in ChromaDB archive")
        zf.extractall(index_dir)

    marker.write_text("ready", encoding="utf-8")
    print("ChromaDB index extracted successfully.", flush=True)
else:
    print("ChromaDB index already present in persistent volume.", flush=True)

port = os.getenv("PORT", "7860")
print(f"Starting FastAPI on port {port}...", flush=True)

subprocess.run(
    ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", port],
    check=True,
)
