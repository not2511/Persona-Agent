# Persona-Adaptive Customer Support Agent

## Overview

This project implements a Persona-Adaptive Customer Support Agent capable of:

- Detecting customer persona (Technical Expert, Frustrated User, Business Executive)
- Retrieving relevant knowledge base (KB) content using semantic search (RAG)
- Adapting response tone dynamically based on persona
- Escalating complex or sensitive cases to a human agent
- Generating structured handoff summaries with contextual details

The system is modular, production-oriented, and includes structured logging for observability.

---

## Architecture

### High-Level Flow

User Input  
→ Persona Detection  
→ Knowledge Retrieval (FAISS + Embeddings)  
→ Persona-Adaptive Response Generation  
→ Escalation Decision  
→ Structured Human Handoff (if required)  
→ JSON Logging  

---

## Core Components

### 1. Persona Detection (`persona.py`)

Uses an LLM-based classification prompt to identify:

- `TECHNICAL_EXPERT`
- `FRUSTRATED_USER`
- `BUSINESS_EXECUTIVE`

Returns structured JSON:

```json
{
  "persona": "FRUSTRATED_USER",
  "confidence": 0.91,
  "reason": "User expresses dissatisfaction and emotional language."
}
```

---

### 2. Knowledge Retrieval (`retriever.py`)

Implements Retrieval-Augmented Generation (RAG):

- Embedding model: `text-embedding-3-small`
- Vector store: FAISS (L2 similarity search)
- Top-k semantic retrieval

This ensures responses are grounded in knowledge base context and reduces hallucinations.

---

### 3. Persona-Adaptive Response (`responder.py`)

The system dynamically modifies tone:

- Technical Expert → concise, precise, technical depth
- Frustrated User → empathetic, calm, step-by-step
- Business Executive → strategic, impact-focused, efficient

Only retrieved KB context is used to generate responses.

---

### 4. Escalation Engine (`escalation.py`)

Escalation triggers if:

- Customer explicitly requests a human agent
- Strong dissatisfaction is detected
- Billing or security issues arise
- Persona confidence is low
- Repeated technical failures occur

---

### 5. Structured Human Handoff

When escalation occurs, the system generates:

```json
{
  "issue_summary": "...",
  "attempted_resolution": "...",
  "customer_emotional_state": "...",
  "priority": "HIGH"
}
```

This enables seamless transition to human support with full context.

---

### 6. Observability & Logging

Each interaction is saved in `demo_outputs/` as structured JSON:

```json
{
  "timestamp": "...",
  "user_input": "...",
  "persona_detected": {...},
  "retrieved_chunks": [...],
  "response": "...",
  "escalated": true,
  "handoff_summary": {...}
}
```

This supports traceability and system auditing.

---

## Project Structure

```
persona_agent/
│
├── main.py
├── persona.py
├── retriever.py
├── responder.py
├── escalation.py
├── config.py
├── kb/company_faq.txt
├── demo_outputs/
└── README.md
```

---

## Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv venv
```

Activate (Windows):

```bash
venv\Scripts\activate
```

---

### 2. Install Dependencies

```bash
pip install --upgrade openai faiss-cpu python-dotenv numpy
```

---

### 3. Add API Key

Create a `.env` file:

```
OPENAI_API_KEY=your_key_here
```

---

### 4. Run the Agent

```bash
python main.py
```

Enter user input when prompted.

Each execution generates a structured JSON log inside `demo_outputs/`.

---

## Example Test Cases

1. Technical Issue  
   `"I'm getting a 500 error when calling your API with OAuth2."`

2. Frustrated Customer  
   `"This is ridiculous. Your app keeps crashing and I'm done."`

3. Business Evaluation  
   `"We're evaluating this for 300 employees. What's your SLA?"`

4. Escalation Case  
   `"I want to speak to a human. This is unacceptable."`

---

## Model Usage

- `gpt-4o-mini` for persona classification and response generation
- `text-embedding-3-small` for semantic retrieval

Chosen for cost-efficiency and balanced performance.

---

## Design Rationale

LLM-based persona detection was selected instead of a traditional classifier to:

- Avoid separate model training
- Maintain flexibility for future persona expansion
- Leverage contextual reasoning rather than keyword matching
- Reduce system complexity while maintaining high accuracy

FAISS was chosen for lightweight, local vector indexing without requiring external infrastructure.

---

## Future Improvements

- Sentiment scoring integration
- Persistent conversation memory
- Metrics dashboard (persona distribution, escalation rate)
- FastAPI wrapper for API deployment
- Docker containerization
