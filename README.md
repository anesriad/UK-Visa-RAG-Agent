# UK visa source-grounded Q&A RAG + Agent system

An end-to-end Retrieval Augmented Generation project for answering UK visa questions using official GOV.UK sources.

The goal is to build a practical visa Q&A system that retrieves trusted information, generates source-backed answers, and presents them through a simple web app.

This project is built as a realistic AI engineering portfolio project, with ingestion, storage, retrieval, generation, evaluation, testing, and deployment.

---

## Scope (for now)

The first version will focus on six UK visa areas:

* Skilled Worker
* Student
* Graduate
* Partner / Spouse
* Visitor
* Indefinite Leave to Remain

The system will use official GOV.UK pages, UKVI guidance, and Immigration Rules where relevant.

---

## Project Goal

The aim is to help users ask natural language questions about UK visas and receive clear answers based on retrieved official sources.

Each answer should include:

* a clear response
* supporting source links
* relevant context from GOV.UK
* a short note that the answer is general information, not legal advice

The app will not store conversation history.

---

## High-Level Architecture

The planned flow is:

```text
GOV.UK Sources
→ Ingestion
→ PostgreSQL Raw Storage
→ Cleaning and Chunking
→ Embeddings
→ OpenSearch Hybrid Retrieval
→ Reranking
→ Context Building
→ LangGraph Validation
→ LLM Generation
→ FastAPI
→ Streamlit
→ Docker Compose
→ AWS Deployment
```

---

## Main Components

### Data Ingestion

Fetch official visa content, extract useful metadata, and store the raw source data in PostgreSQL.

A weekly refresh job will check for source changes and update only changed pages.

### Storage

PostgreSQL will store raw pages, cleaned text, chunks, metadata, source URLs, timestamps, and content hashes.

### Retrieval

OpenSearch will be used for hybrid search, combining keyword search with semantic search.

The retrieval layer will select the most relevant source chunks before sending context to the LLM.

### Generation

The LLM will generate answers using only the retrieved evidence.

Answers should be grounded, clear, and linked back to official sources.

### Validation

LangGraph will provide a lightweight validation flow for scope checks, retrieval checks, answer checks, and safe refusals when the system does not have enough evidence.

### API and UI

FastAPI will expose the backend `/ask` endpoint.

Streamlit will provide a simple interface where users can ask visa questions and view source-backed answers.

### Evaluation and Monitoring

Opik will be used to track prompts, retrieved chunks, outputs, latency, errors, and prompt versions.

### Testing and Deployment

The project will include basic tests and GitHub Actions for CI/CD.

The first deployment target is a low-cost AWS setup using a small EC2 instance and Docker Compose.

---

## Success Criteria

A successful first version should be able to:

* fetch official GOV.UK visa content
* store raw and processed data
* create useful chunks with source metadata
* index chunks in OpenSearch
* retrieve relevant evidence using hybrid search
* generate source-backed answers
* handle unclear questions safely
* expose a FastAPI endpoint
* run through a Streamlit UI
* deploy on AWS with Docker Compose

---

## Disclaimer

This project is for educational and portfolio purposes.

The answers are based on retrieved GOV.UK information and should not be treated as legal advice. Users should always check official GOV.UK guidance or speak to a qualified immigration adviser for personal legal decisions.
