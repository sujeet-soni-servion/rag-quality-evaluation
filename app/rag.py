from pypdf import PdfReader
import os

import chromadb
from . import llm

client=chromadb.PersistentClient(path="./chroma_db")
_col=client.get_or_create_collection(name="documents")


def _pages(path:str):
    if path.lower().endswith(".pdf"):
        for n, page in enumerate(PdfReader(path).pages, 1):
            yield n, page.extract_text() or ""
    else:
        yield 1, open(path, encoding="utf-8").read()

def _chunk(text:str, size=int(os.getenv("CHUNK_WORDS", 60)), overlap=int(os.getenv("OVERLAP_SIZE", 10))):
    words = text.split()

    step = size - overlap
    for i in range(0, max(len(words), 1), step):
        piece = " ".join(words[i:i + size])
        if piece:
            yield piece

def ingest(path:str) -> int:
    name=os.path.basename(path)

    ids, docs, metas= [], [], []
    for page_no, text in _pages(path):
        for j, chunk in enumerate(_chunk(text)):
            ids.append(f"{name}-{page_no}-c{j}")
            docs.append(chunk)
            metas.append({ "source": name, "page": page_no})
    if docs:
        _col.upsert(ids=ids, documents=docs, metadatas=metas, embeddings=llm.embed(docs))
    return len(docs)

def retrieve(query:str, top_k:int=3):
    resp=_col.query(query_embeddings=llm.embed(query), n_results=top_k)
    return [{"text": d, "source": m["source"], "page": m["page"], "distance": dist}
            for d, m, dist in zip(resp["documents"][0], resp["metadatas"][0], resp["distances"][0])]

def build_prompt(question:str, hits:list[dict]) -> list[dict]:
    context= "\n\n".join(f"[{i}], ({h["source"]}, page {h["page"]}\n{h["text"]})"
                        for i, h in enumerate(hits, 1))
    system=("Answer ONLY from the numbered context. Cite sources like [1], [2]. "
              "If the answer is not in the context, say \"I don't know based on the provided documents.\"")
    return [{ "role": "system", "content": system},
            { "role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}]

def ask(question:str, model:str, top_k:int):
    hits=retrieve(question, top_k)
    answer=llm.chat(model, build_prompt(question, hits))
    return {
        "question": question,
        "model": model,
        "answer":  answer,
        "sources": [{ "ref": i, "source": h["source"], "page": h["page"], "snippet": h["text"][:200]}
                    for i, h in enumerate(hits, 1)]
    }
