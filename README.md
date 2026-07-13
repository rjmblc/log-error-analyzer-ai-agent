# 🔍 IncidentIQ AI

### Agentic AI for Intelligent Error Analysis & Root Cause Diagnosis

IncidentIQ AI is an **Agentic AI-powered incident analysis and resolution assistant** that analyzes application error logs, identifies probable root causes, classifies issue severity, and recommends actionable fixes.

The application uses a **CrewAI agent equipped with a custom log analysis tool and Google's Gemini LLM** to transform raw application errors and stack traces into clear, structured, and actionable technical insights.

---

## ✨ What IncidentIQ AI Does

Paste an application error log, exception, or stack trace into the chat interface, and IncidentIQ AI will analyze it and return:

- **Error Category** — Classifies the issue into categories such as Database Connectivity, Authentication, Network, Timeout, Dependency, Memory, Application Code, File System, API, or Unknown.
- **Probable Root Cause** — Identifies the most likely underlying cause based on available log evidence.
- **Severity** — Classifies the issue as Critical, High, Medium, or Low.
- **Recommended Fix** — Provides practical and actionable troubleshooting steps.
- **Explanation of Why** — Explains the technical evidence behind the diagnosis.

---

## 🏗️ Architecture

IncidentIQ AI follows a clean, layered architecture:

```text
┌───────────────────────────────┐
│      Streamlit Frontend       │
│   User enters an error log    │
└───────────────┬───────────────┘
                │ HTTP Request
                ▼
┌───────────────────────────────┐
│         FastAPI Route         │
│  Request validation & routing │
└───────────────┬───────────────┘
                ▼
┌───────────────────────────────┐
│         Service Layer         │
│   Application orchestration   │
└───────────────┬───────────────┘
                ▼
┌───────────────────────────────┐
│         CrewAI Crew           │
│   Coordinates agent & task    │
└───────────────┬───────────────┘
                ▼
┌───────────────────────────────┐
│      Log Analyzer Task        │
│ Defines analysis instructions │
│   & structured output format  │
└───────────────┬───────────────┘
                ▼
┌───────────────────────────────┐
│      Log Analyzer Agent       │
│  Reasons about error evidence │
│      using Gemini LLM         │
└───────────────┬───────────────┘
                ▼
┌───────────────────────────────┐
│      Log Analyzer Tool        │
│ Detects known error patterns, │
│ exceptions & technical signals│
└───────────────┬───────────────┘
                ▼
┌───────────────────────────────┐
│     Structured AI Response    │
│ Category │ Cause │ Severity   │
│ Fix │ Technical Explanation   │
└───────────────────────────────┘
```

### Request Flow

```text
User Error Log
      ↓
Streamlit Frontend
      ↓
FastAPI Route
      ↓
Service Layer
      ↓
CrewAI Crew
      ↓
Task → Agent → Custom Tool
      ↓
Gemini LLM Reasoning
      ↓
Pydantic Structured Output
      ↓
FastAPI JSON Response
      ↓
Streamlit UI
```

---

## 🧠 How the AI Agent Works

IncidentIQ AI separates **fact extraction** from **AI reasoning**.

### Custom Log Analyzer Tool

The custom tool performs deterministic analysis of the submitted error log. It detects known technical patterns such as:

```text
Database Connectivity
Authentication
Authorization
Timeout
Network
Memory
Dependency
File System
Application Code
```

For example, given:

```text
pymongo.errors.ServerSelectionTimeoutError:
localhost:27017: [WinError 10061]
No connection could be made because the target machine actively refused it.
```

The tool may identify:

```json
{
  "detected_patterns": [
    "database_connectivity",
    "timeout"
  ],
  "matched_keywords": [
    "connection refused",
    "timeout"
  ],
  "log_length": 178,
  "has_stack_trace": false
}
```

### AI Agent Reasoning

The Gemini-powered CrewAI agent uses:

- The original error log
- Evidence detected by the custom tool
- Relevant previous conversation context
- Technical reasoning instructions

The agent then produces a structured diagnosis without intentionally inventing unsupported technical details.

---

## 📋 Example Analysis

### Input

```text
pymongo.errors.ServerSelectionTimeoutError:
localhost:27017: [WinError 10061]
No connection could be made because the target machine actively refused it.
MongoDB connection failed after 30 seconds.
```

### Output

```json
{
  "error_category": "Database Connectivity",
  "probable_root_cause": "The MongoDB server is either not running, not accessible from the application's host, or a firewall is blocking the connection on port 27017.",
  "severity": "High",
  "recommended_fix": "Verify that the MongoDB server is running, validate its network configuration, inspect firewall rules, and confirm that the connection string contains the correct hostname and port.",
  "explanation_of_why": "The ServerSelectionTimeoutError combined with WinError 10061 indicates that the connection attempt to localhost:27017 was actively refused."
}
```

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| **Python** | Core programming language |
| **CrewAI** | Agent, task, crew, and tool orchestration |
| **Google Gemini** | Large Language Model for technical reasoning |
| **FastAPI** | REST API backend |
| **Pydantic** | Request validation and structured AI output |
| **Streamlit** | Interactive chat-based frontend |
| **Uvicorn** | ASGI server for FastAPI |
| **python-dotenv / pydantic-settings** | Environment-based configuration management |

---

## 📁 Project Structure

```text
log-error-analyzer-ai-agent/
│
├── frontend/
│   └── app.py
│
├── src/
│   ├── agents/
│   │   └── log_analyzer_agent.py
│   │
│   ├── api/
│   │   ├── routes/
│   │   │   └── log_analyzer_route.py
│   │   │
│   │   └── schemas/
│   │       └── log_analyzer_schema.py
│   │
│   ├── config/
│   │   └── settings.py
│   │
│   ├── crews/
│   │   └── log_analyzer_crew.py
│   │
│   ├── services/
│   │   └── log_analyzer_service.py
│   │
│   ├── tasks/
│   │   └── log_analyzer_task.py
│   │
│   ├── tools/
│   │   └── log_analyzer_tool.py
│   │
│   └── main.py
│
├── tests/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd log-error-analyzer-ai-agent
```

### 2. Create a Virtual Environment

#### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

#### macOS / Linux

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

For CrewAI's native Google Gemini provider, ensure the required integration is installed:

```bash
pip install "crewai[google-genai]"
```

---

## 🔐 Environment Configuration

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
MODEL_NAME=gemini/gemini-2.5-flash
TEMPERATURE=0.2

API_HOST=localhost
API_PORT=8000
CHAT_ENDPOINT_URL=http://localhost:8000/chat/answer
```

> **Important:** Never commit your `.env` file or API keys to GitHub.

Add the following to `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
*.pyc
.pytest_cache/
```

---

## ▶️ Running the Application

The backend and frontend run as separate processes.

### Terminal 1 — Start the FastAPI Backend

From the project root:

```bash
uvicorn src.main:app --reload
```

The backend will be available at:

```text
http://localhost:8000
```

FastAPI's interactive Swagger documentation is available at:

```text
http://localhost:8000/docs
```

### Terminal 2 — Start the Streamlit Frontend

Open another terminal, activate the same virtual environment, and run:

```bash
streamlit run frontend/app.py
```

Streamlit will open the application in your browser.

---

## 🔌 API Usage

### Endpoint

```text
POST /chat/answer
```

### Example Request

```json
{
  "chat_history": [
    {
      "role": "user",
      "content": "pymongo.errors.ServerSelectionTimeoutError: localhost:27017 connection refused"
    }
  ]
}
```

### Example Response

```json
{
  "error_category": "Database Connectivity",
  "probable_root_cause": "The MongoDB service may not be running or accepting connections on the configured host and port.",
  "severity": "High",
  "recommended_fix": "Verify that MongoDB is running, confirm the hostname and port, and inspect network and firewall connectivity.",
  "explanation_of_why": "The log contains ServerSelectionTimeoutError and connection refused indicators, which point to a database connectivity failure."
}
```

---

## 🧪 Sample Error Logs to Test

### Database Connectivity

```text
pymongo.errors.ServerSelectionTimeoutError:
localhost:27017: [WinError 10061]
No connection could be made because the target machine actively refused it.
```

### Missing Dependency

```text
Traceback (most recent call last):
  File "app.py", line 25, in <module>
    import stripe
ModuleNotFoundError: No module named 'stripe'
```

### Out of Memory

```text
2026-07-13 17:22:51 ERROR DataProcessingJob -
java.lang.OutOfMemoryError: Java heap space
Application terminated unexpectedly.
```

### API Timeout

```text
2026-07-13 16:10:45 ERROR PaymentService -
Request to payment service timed out after 30000ms.
java.net.SocketTimeoutException: Read timed out.
```

### Unknown / Insufficient Evidence

```text
2026-07-13 19:02:33 ERROR OrderProcessingService -
Operation failed unexpectedly. Unable to complete request.
```

A well-behaved agent should acknowledge insufficient evidence rather than inventing a specific root cause.

---

## 🧩 Key Design Principles

The application follows several software engineering and Agentic AI design principles:

- **Separation of concerns** — API routes, services, agents, tasks, tools, crews, and schemas have distinct responsibilities.
- **Thin API routes** — Routes handle HTTP concerns and delegate business logic to the service layer.
- **Structured AI output** — Pydantic models enforce a predictable response structure.
- **Deterministic tool execution** — The custom tool extracts known technical indicators without relying on an LLM.
- **Evidence-based reasoning** — The AI agent is instructed to distinguish evidence from assumptions.
- **Configuration management** — API keys and environment-specific settings are externalized.
- **Conversation context** — Previous chat history can provide relevant context for follow-up analysis.

---

## 🎯 Why I Built This Project

The goal of IncidentIQ AI is to demonstrate how **Agentic AI can be integrated into a production-style application architecture** rather than using an LLM as a standalone chatbot.

The project demonstrates:

- Designing an AI agent with a specialized role, goal, and backstory
- Creating a custom deterministic CrewAI tool
- Defining tasks with explicit instructions and structured output
- Orchestrating agents and tasks through a CrewAI crew
- Integrating an AI workflow with a FastAPI service layer
- Validating requests and AI responses using Pydantic
- Building an interactive Streamlit frontend
- Maintaining conversation context across user interactions

---

## 🔮 Future Enhancements

Potential future improvements include:

- Support for uploading complete log files
- Multi-agent incident investigation
- Specialized agents for database, network, API, and infrastructure failures
- Integration with observability platforms such as Splunk and Datadog
- Retrieval-Augmented Generation (RAG) over historical incidents and resolution documents
- Vector database integration for finding similar past incidents
- Automated incident summarization
- Suggested remediation commands with human approval
- Incident severity prioritization and escalation workflows
- Integration with ticketing platforms such as Jira or ServiceNow
- Docker-based deployment
- Authentication and role-based access control
- Automated unit and integration test coverage

---

## ⚠️ Limitations

IncidentIQ AI is a demonstration and learning project. AI-generated diagnoses may not always be accurate, particularly when logs are incomplete, ambiguous, or lack sufficient context.

Recommendations should be reviewed by qualified engineers before being applied to production systems.

Do not paste sensitive information such as:

- Passwords
- API keys
- Access tokens
- Private customer information
- Production credentials
- Unredacted connection strings containing secrets

---

## 📌 Project Status

**Current Version:** Initial working prototype

Current capabilities:

- Single specialized CrewAI agent
- Single custom log analysis tool
- Structured Pydantic output
- Error categorization
- Probable root-cause analysis
- Severity classification
- Recommended remediation steps
- Technical reasoning explanation
- FastAPI REST API
- Streamlit chat interface
- Conversation history support

---

## 👤 Author

**Rajmohan Balachandran**

Built as a hands-on Agentic AI engineering project using CrewAI, Google Gemini, FastAPI, Pydantic, and Streamlit.

---

## ⭐ Acknowledgements

This project uses open-source frameworks and AI technologies including CrewAI, FastAPI, Pydantic, Streamlit, and Google's Gemini models.

If you find this project useful, consider giving the repository a ⭐.

---

**IncidentIQ AI — Turning raw error logs into actionable technical insights.**