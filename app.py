"""Small offline RAG-style FAQ bot using local TF-IDF-like vectors and cosine similarity."""
from pathlib import Path
import math, re

ROOT = Path(__file__).parent
DATA = ROOT / "data"

STOP_WORDS = {"the","a","an","is","are","to","of","and","or","in","on","for","what","how","where","when","do","i","can","my","about","tell","me"}

def tokenize(text):
    return [w for w in re.findall(r"[a-z0-9']+", text.lower()) if w not in STOP_WORDS]

def make_vector(text, vocabulary):
    tokens = tokenize(text)
    counts = {w: tokens.count(w) for w in vocabulary}
    norm = math.sqrt(sum(v*v for v in counts.values())) or 1.0
    return {w: v/norm for w, v in counts.items()}

def cosine(a, b):
    return sum(a.get(k, 0.0) * b.get(k, 0.0) for k in set(a) | set(b))

def load_documents():
    docs = []
    for path in sorted(DATA.glob("*.txt")):
        docs.append({"source_id": path.stem.upper(), "filename": path.name,
                     "page": 1, "text": path.read_text(encoding="utf-8")})
    return docs

def build_index(docs):
    vocab = sorted({w for d in docs for w in tokenize(d["text"])})
    records = []
    for d in docs:
        records.append({**d, "embedding": make_vector(d["text"], vocab)})
    return records, vocab

def retrieve(question, records, vocab, top_k=2):
    if not question.strip():
        return []
    qv = make_vector(question, vocab)
    return sorted(records, key=lambda r: cosine(qv, r["embedding"]), reverse=True)[:top_k]

def answer(question, records, vocab):
    hits = retrieve(question, records, vocab)
    if not hits or cosine(make_vector(question, vocab), hits[0]["embedding"]) < 0.18:
        return "I could not find this in the local FAQ documents. Please contact the library or Examination Cell.", hits
    # Return grounded excerpts rather than inventing a generative response.
    snippets = []
    for hit in hits:
        sentences = re.split(r"(?<=[.!?])\s+", hit["text"].strip())
        scored = [(sum(1 for t in tokenize(question) if t in tokenize(s)), s) for s in sentences]
        best = max(scored, default=(0, ""))[1]
        if best:
            snippets.append(f'{hit["source_id"]}: {best}')
    return " ".join(snippets), hits

def general_leave_answer():
    return ("General, non-grounded answer: Leave procedures often require advance notice, "
            "a reason, and approval. Rules vary by institution; check your own handbook.")

def main():
    records, vocab = build_index(load_documents())
    print("Central Learning Library & Exam FAQ Bot (fictional demo)")
    print("Ask a question, or type exit.")
    while True:
        q = input("\nQuestion: ").strip()
        if q.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break
        result, hits = answer(q, records, vocab)
        print("Answer:", result)
        if hits:
            print("Retrieved:", ", ".join(f'{h["filename"]} (page {h["page"]})' for h in hits))

if __name__ == "__main__":
    main()
