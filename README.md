# 🚀 SWYNEX - Task 2: Build Retrieval Pipeline
### 📄 Document Assistant | 🔍 Retrieval System | 🐍 Python

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Tests](https://img.shields.io/badge/Tests-3%2F3%20PASS-success)
![Input](https://img.shields.io/badge/Input-24%20Docs-orange)

> ✨ Built a smart Document Assistant that finds the right answer — and knows when to say **"I can't share that"**!

---

## 🎯 What Did I Build?

| Feature | Details |
| :--- | :--- |
| 📚 **Index** | Tokenize `text + question + section` |
| 🔍 **Retrieve** | Jaccard overlap + section bonus → Top-3 |
| 💬 **Answer** | Return `expected_answer` of best doc |
| 🛡️ **Privacy Safe** | Abstains on private-record requests |
| ⚠️ **Empty Safe** | Returns `empty_input`, never crashes |

---

## 🔄 Original-to-Output Workflow

```mermaid
practice-data.csv (24 docs)
        ↓
retrieval.py → tokens() + load_docs() + retrieve()
        ↓
Top-3 Ranked Excerpts
        ↓
✅ Answer  OR  🛡️ Abstain  OR  ⚠️ No Match
