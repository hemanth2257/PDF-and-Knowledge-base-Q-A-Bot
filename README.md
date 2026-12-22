# PDF and Knowledge-base Q&A Bot

A small offline Retrieval-Augmented Generation (RAG-style) practical for a fictional library and examination FAQ. All handbook and FAQ content in `data/` is synthetic and created for this exercise.

## Files
- `app.py` — local question-answering and retrieval demo.
- `data/*.txt` — four fictional source documents.
- `manifest.csv` — source ID, date, audience and extraction status.
- `architecture.md` — ingestion/query flow and stored data.
- `chunking_demo.py` — 40-word chunks with 10-word overlap.
- `pdf_extract.py` — creates an approved fictional two-page PDF and extracts its text.
- `vector_store_sample.json` — three chunk records with source and page provenance.
- `evaluation.csv` — test cases and actual results from the run.

## Run
Python 3.9+ recommended.

```bash
python app.py
python chunking_demo.py
pip install reportlab pypdf
python pdf_extract.py
```

No external API key or internet connection is required for the FAQ bot.

## General answer vs grounded answer
Example question: **How do I apply for leave?**

General answer: "Leave procedures often require advance notice, a reason, and approval. Rules vary by institution; check your own handbook."

Grounded answer from `leave_handbook.txt`: "A student who needs leave must submit a leave request to the class mentor before the absence whenever possible. For illness or an emergency, the student must inform the class mentor within two working days after returning. Medical leave requests longer than three consecutive working days should include a medical certificate."

The grounded response is tied to the fictional handbook, rather than assuming a universal leave policy.

## Implementation note
For clarity and to avoid requiring a paid model, this exercise uses normalized term-frequency vectors and cosine similarity as a simple local vector-search substitute. This demonstrates retrieval and provenance, but is **not** a production neural embedding model or a full generative LLM. The bot returns retrieved source sentences so that answers remain grounded.

## Key observations
1. Source IDs and page numbers make retrieved answers traceable.
2. Overlap preserves context near chunk boundaries, at the cost of repeated words.
3. PDF extraction may preserve text while changing visual line breaks; always compare extracted text with the rendered pages.

## PDF visual check
Run `python pdf_extract.py`, open `data/fictional_handbook_sample.pdf`, and compare both pages with `outputs/pdf_extracted_text.txt`. Update `manifest.csv` extraction status from `pending` to the observed result after checking.
