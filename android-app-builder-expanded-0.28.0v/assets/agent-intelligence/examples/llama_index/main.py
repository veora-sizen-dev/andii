"""LlamaIndex RAG demo for bounded UTF-8 .txt files; in-memory index only."""
from __future__ import annotations

import argparse
import os
from pathlib import Path

MAX_FILES = 20
MAX_FILE_BYTES = 250_000
MAX_TOTAL_BYTES = 500_000
MAX_QUERY_CHARS = 2_000


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory of user-authorized UTF-8 .txt files")
    parser.add_argument("--query", default="Summarize the key points, citing available evidence.")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    root = args.directory.resolve()
    files = sorted(p for p in root.glob("*.txt") if p.is_file())[:MAX_FILES]
    if not root.is_dir() or not files:
        parser.error("directory must contain at least one direct-child .txt file")
    if any(p.stat().st_size > MAX_FILE_BYTES for p in files):
        parser.error(f"each selected text file must be <= {MAX_FILE_BYTES} bytes")
    if sum(p.stat().st_size for p in files) > MAX_TOTAL_BYTES or len(args.query) > MAX_QUERY_CHARS:
        parser.error(f"total selected documents must be <= {MAX_TOTAL_BYTES} bytes and query <= {MAX_QUERY_CHARS} characters")
    if args.dry_run:
        print(f"dry-run: {len(files)} bounded text files; no embedding/query request made")
        return 0
    if not os.getenv("OPENAI_API_KEY"):
        parser.error("set OPENAI_API_KEY in the backend secret manager")
    try:
        from llama_index.core import Document, Settings, VectorStoreIndex
        from llama_index.embeddings.openai import OpenAIEmbedding
        from llama_index.llms.openai import OpenAI
    except ImportError as exc:
        parser.error("install the selected pinned LlamaIndex core and OpenAI integration packages: " + str(exc))
    try:
        Settings.llm = OpenAI(model="gpt-4o-mini", timeout=20.0, max_retries=0, max_tokens=512)
        Settings.embed_model = OpenAIEmbedding(model="text-embedding-3-small", timeout=20.0, max_retries=0)
        docs = [Document(text=p.read_text(encoding="utf-8"), metadata={"source": p.name}) for p in files]
        index = VectorStoreIndex.from_documents(docs, show_progress=False)
        response = index.as_query_engine(similarity_top_k=min(3, len(docs))).query(args.query)
    except Exception as exc:
        print(f"ingest/query failed; no retry was attempted: {type(exc).__name__}: {exc}")
        return 2
    print(response)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
