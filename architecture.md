# RAG architecture and workflow

```text
INGESTION PATH
TXT / approved PDF
      |
      v
Load files -> extract text -> clean -> split into chunks
      |                              |
      v                              v
manifest.csv (source metadata)   chunks + source_id + page
                                     |
                                     v
                         local vector representation
                                     |
                                     v
                         vector_store_sample.json

QUERY PATH
User question -> tokenize/vectorize question -> cosine similarity search
                                     |
                                     v
                         retrieve top matching chunks
                                     |
                                     v
                    answer with retrieved excerpt + source
```

**Data stored between the two paths:** cleaned text chunks, source ID, filename, page number, audience/publication metadata, and vector representation. The demo stores vectors in memory and a small provenance example in `vector_store_sample.json`; it does not use a hosted vector database. The vector is a transparent normalized term-frequency representation, not a trained neural embedding.
