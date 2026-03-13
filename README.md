# Basic Semantic Search with Sentence Embeddings

## Overview

This example demonstrates a **basic semantic search system**.

Traditional search engines rely on **keyword matching**. If a query does not contain the exact words used in a document, the search may fail to retrieve relevant results.

Semantic search solves this problem by comparing the **meaning of text**, rather than exact words.

This is achieved by converting text into **vector embeddings** and comparing them using similarity metrics.

The example below shows how to retrieve the most relevant document for a given query using sentence embeddings.


---

## How Semantic Search Works

Semantic search typically involves three steps:

### 1. Convert Documents into Embeddings

Each document is transformed into a vector representation using a language model.

Example:

```
"Pizza is a popular Italian dish"
↓
[0.12, -0.48, 0.91, ...]
```

These vectors represent the **semantic meaning** of the text.

---

### 2. Embed the Query

When a user submits a search query, it is converted into a vector using the same embedding model.

Example:

```
"food with cheese"
↓
[0.09, -0.37, 0.82, ...]
```

---

### 3. Compare Similarity

The query vector is compared with all document vectors using **cosine similarity**.

The document whose vector is **closest to the query vector** is considered the most relevant.

---

## Why This Works

Even if the query does not share the same words as a document, the embedding model captures semantic relationships.

Example:

Query:

```
food with cheese
```

Document:

```
Pizza is a popular Italian dish made with cheese
```

Even if the words differ, the embeddings capture the **conceptual similarity** between them.

---

## Libraries Used

Sentence embeddings are generated using:

* sentence-transformers

Cosine similarity is computed using:

* scikit-learn

Embedding model:

```
all-MiniLM-L6-v2
```

This model produces **384-dimensional sentence embeddings**.

---

## Installation

Install the required dependencies:

```
pip install sentence-transformers scikit-learn
```

---

## Running the Example

Execute the script:

```
python main.py
```

Example output:

```
Query: food with cheese

Most similar document:
Pizza is a popular Italian dish made with cheese and tomato sauce.
```

The system retrieves the document whose **semantic meaning** is closest to the query.

---

## Applications

Semantic search is a fundamental component of many modern AI systems, including:

* document retrieval pipelines
* question answering systems
* knowledge base search
* recommendation engines
* retrieval-augmented generation (RAG)

---

## References

* Hugging Face
* sentence-transformers
* scikit-learn
