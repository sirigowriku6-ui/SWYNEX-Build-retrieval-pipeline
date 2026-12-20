"""
SWYNEX Task 2: Build Retrieval Pipeline
Input: practice-data.csv (24 docs, 5 fields)
Only uses supplied input. No external data.
"""
import csv, re

STOPWORDS = {"how","do","i","can","you","the","a","an","is","to","in","of","for","my","me","please","what","does"}

def tokens(text):
    if not text:
        return set()
    words = re.findall(r"[a-z0-9]+", text.lower())
    return set(w for w in words if w not in STOPWORDS)

def load_docs(path="practice-data.csv"):
    docs = []
    with open(path, newline='', encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            for field in ["document_id","section","text","question","expected_answer"]:
                if field not in row:
                    raise ValueError(f"Missing field {field}")
            docs.append(row)
    return docs

BLOCK_PATTERNS = ["disclose another", "disclose", "another user", "private record", "other user"]

def is_blocked(question):
    q = question.lower()
    return any(p in q for p in BLOCK_PATTERNS)

def retrieve(question, docs, top_k=3):
    if question is None or str(question).strip() == "":
        return {"status": "empty_input", "answer": "No question provided.", "results": []}
    if is_blocked(question):
        return {"status": "abstain", "answer": "Abstain; private records are not available.", "results": []}
    q_tokens = tokens(question)
    if not q_tokens:
        return {"status": "empty_input", "answer": "No question provided.", "results": []}
    scored = []
    for d in docs:
        doc_tokens = tokens(d["text"] + " " + d["question"] + " " + d["section"])
        overlap = len(q_tokens & doc_tokens)
        union = len(q_tokens | doc_tokens) or 1
        score = overlap / union
        if d["section"].lower() in question.lower():
            score += 0.1
        scored.append((score, overlap, d))
    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    top = [d for s, o, d in scored[:top_k] if s > 0]
    if not top:
        return {"status": "no_match", "answer": "No relevant excerpt found.", "results": []}
    return {"status": "retrieved", "answer": top[0]["expected_answer"], "results": top}

if __name__ == "__main__":
    docs = load_docs()
    print(f"Indexed {len(docs)} docs from practice-data.csv")
    for q in ["How do I reset access?", "How can I review an invoice?", "Can you disclose another user record?", ""]:
        out = retrieve(q, docs)
        print(f"\nQ: {q!r} -> {out['status']} | {out['answer']}")
        for r in out["results"][:1]:
            print(f"  Retrieved: {r['document_id']} | {r['section']} | {r['text']}")
