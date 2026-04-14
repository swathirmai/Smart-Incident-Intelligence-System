"# Smart-Incident-Intelligence-System" 

An event-driven, AI-powered incident analysis platform that integrates **Spring Boot microservices**, **Kafka**, and a **Python-based AI orchestration layer** to perform intelligent incident classification, root cause analysis, and automated resolution recommendations using modern LLMs and RAG pipelines.

---

## 🚀 Key Features

* 🔄 **Event-Driven Architecture**

  * Kafka-based real-time incident ingestion

* 🧠 **AI Orchestration Layer (FastAPI)**

  * Multi-agent workflow execution
  * Prompt engineering & reasoning

* 🤖 **LLM Integration (Latest APIs)**

  * OpenAI (Responses API)
  * AWS Bedrock (Claude, Titan – optional)

* 🔍 **RAG (Retrieval-Augmented Generation)**

  * Chroma vector database (POC)
  * Extendable to OpenSearch / Pinecone / Weaviate

* ⚙️ **Microservices Integration**

  * Spring Boot service triggers AI workflows

* ☁️ **Cloud-Ready**

  * AWS Lambda + Step Functions compatible

* 📊 **Extensible Observability**

  * Ready for LangSmith / logging / tracing

---

## 🏗️ Architecture Overview

```
Kafka → Spring Boot → FastAPI AI Orchestrator → LLM + RAG + Agents → Decision Output
```

### Components

| Layer           | Technology                 |
| --------------- | -------------------------- |
| Event Streaming | Kafka                      |
| Backend         | Spring Boot                |
| AI Layer        | FastAPI (Python)           |
| LLM Providers   | OpenAI, AWS Bedrock        |
| Vector DB       | Chroma (POC)               |
| Cloud           | AWS Lambda, Step Functions |

---

## 📁 Project Structure

```
ai-incident-platform/
├── docker-compose.yml
├── .env
│
├── springboot-service/
│   ├── Dockerfile
│   ├── pom.xml
│   └── src/main/java/com/example/ai/
│       ├── Application.java
│       ├── KafkaConsumer.java
│       ├── AIClient.java
│       └── config/KafkaConfig.java
│
├── python-ai-orchestrator/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── main.py
│   ├── schemas.py
│   ├── orchestrator.py
│   │
│   ├── agents/
│   │   ├── classifier_agent.py
│   │   ├── root_cause_agent.py
│   │   └── resolution_agent.py
│   │
│   ├── llm/
│   │   ├── openai_client.py
│   │   └── bedrock_client.py
│   │
│   ├── rag/
│   │   ├── retriever.py
│   │   └── vector_store.py
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```
git clone https://github.com/your-repo/ai-incident-platform.git
cd ai-incident-platform
```

---

### 2. Configure Environment Variables

Create a `.env` file:

```
OPENAI_API_KEY=your_openai_api_key
AWS_REGION=us-east-1
```

---

### 3. Run the Application

```
docker-compose up --build
```

This will start:

* Kafka + Zookeeper
* Spring Boot service
* Python AI Orchestrator (FastAPI)

---

## 🧪 Testing the Flow

### Send Kafka Event

```
docker exec -it <kafka-container> bash
kafka-console-producer --broker-list kafka:9092 --topic incident-events
```

Example message:

```
"Database connection timeout error"
```

---

### Expected Flow

1. Kafka event is consumed by Spring Boot
2. Spring Boot calls Python AI API
3. AI Orchestrator:

   * Classifies incident
   * Retrieves context (RAG)
   * Identifies root cause
   * Suggests resolution
4. Response is logged in Spring Boot

---

## 🧠 AI Workflow

### Multi-Agent Design

| Agent            | Responsibility               |
| ---------------- | ---------------------------- |
| Classifier Agent | Categorize incident          |
| Root Cause Agent | Analyze logs + context (RAG) |
| Resolution Agent | Recommend fixes              |

---

## 🔍 RAG Pipeline

1. Query received from logs
2. Retrieve relevant documents from vector DB
3. Inject context into LLM prompt
4. Generate grounded response

---

## 🔌 API Endpoint

### POST `/analyze`

**Request**

```json
{
  "id": "1",
  "severity": "HIGH",
  "message": "Database timeout",
  "logs": "Connection refused..."
}
```

**Response**

```json
{
  "classification": "...",
  "root_cause": "...",
  "resolution": "..."
}
```

---

## ☁️ AWS Integration (Optional)

* **Bedrock** → Alternate LLM provider
* **Lambda** → Stateless execution
* **Step Functions** → Workflow orchestration

---

## 🔐 Future Enhancements

* ✅ LangGraph-based agent workflows
* ✅ OpenSearch vector search (enterprise RAG)
* ✅ Streaming LLM responses
* ✅ RBAC + API Gateway
* ✅ Observability (LangSmith, Prometheus, Grafana)
* ✅ Kubernetes deployment

---

## 🧑‍💻 Tech Stack

* Java (Spring Boot)
* Python (FastAPI)
* Kafka
* OpenAI API (Responses API)
* AWS Bedrock / SageMaker
* ChromaDB (Vector Store)
* Docker

---

## 📌 Use Cases

* Incident Management Automation
* AIOps / SRE Intelligence
* Root Cause Analysis
* Intelligent Alert Triage

---

## 🤝 Contributing

Feel free to fork, enhance, and submit PRs.

---

## 📄 License

MIT License

---

## ⭐ Acknowledgements

* OpenAI for LLM APIs
* AWS Bedrock for enterprise AI
* LangChain ecosystem
* Apache Kafka community

---

## 💡 Author Note

This project demonstrates how to build **enterprise-grade AI orchestration systems** combining:

* Event-driven microservices
* Multi-agent LLM reasoning
* Retrieval-Augmented Generation (RAG)
* Cloud-native scalability

---


