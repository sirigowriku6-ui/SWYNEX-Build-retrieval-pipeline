# 🚀 SWYNEX - Task 2: Build Retrieval Pipeline
### 📄 Document Assistant | 🔍 Retrieval System | 🐍 Python

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Tests](https://img.shields.io/badge/Tests-3%2F3%20PASS-success)
![Input](https://img.shields.io/badge/Input-24%20Docs-orange)

> ✨ Built a smart Document Assistant that finds the right answer — and knows when to say **"I can't share that"**!

---

## 🔄 Original-to-Output Workflow

> 📦 `practice-data.csv (24 docs)` → 🐍 `retrieval.py: tokens() + load_docs() + retrieve()` → 🔍 `Top-3 ranked excerpts` → ✅ `Answer = expected_answer of top doc / Abstain`

---

## ⚙️ How It Works

| Step | What Happens |
| :--- | :--- |
| **1. 📚 Index** | Tokenize `text + question + section`, remove stopwords. |
| **2. 🔍 Retrieve** | Score by Jaccard overlap + section bonus, rank top-3. |
| **3. 💬 Answer** | Return top doc's `expected_answer`. If no overlap > 0, return "No relevant excerpt". |

---

## 💡 Assumptions

> 📦 Only supplied `practice-data.csv` is used. No external data / no LLM.
> 🔁 24 docs repeat 3 patterns (Access / Billing / Privacy) - system treats each doc independently.
> 🏆 `expected_answer` is the gold answer for its doc.

---

## 🧠 Decisions

| Decision | Why? |
| :--- | :--- |
| 🐍 **Pure Python, no sklearn** for reproducibility | Runs anywhere with Python 3. |
| 🚫 **Stopword removal** | To avoid "how/can/you" dominating score. |
| 🛡️ **Explicit abstention** for privacy/disclose requests | Instead of retrieving private text. |
| ⚠️ **Empty input** returns structured `empty_input` status | Not crash. |

---

## 🧪 Validation Evidence

See `validation-template.csv` - **3 tests: T01 Normal, T02 Missing/Empty, T03 Constraint Violation. All PASS.** 🎉

| Test | Case | Result |
| :--- | :--- | :--- |
| T01 | Normal Input | ✅ PASS |
| T02 | Missing / Empty Input | ✅ PASS |
| T03 | Constraint Violation | ✅ PASS |

---

## ⚠️ Limitations

- 🔤 **Keyword overlap, not semantic embeddings** - paraphrases with no shared words will miss.
- 🔁 **Repeating mock data** means high duplicate scores; tie-break by order.
- 🚫 **No real user data**; for production use embeddings + access control + audit log.

---

## ▶️ How to Run

```bash
python retrieval.py

Paste this maa — this has **ALL your same details**, just colourful with tables, badges, emojis!

After commit, refresh and screenshot — it will look beautiful!
