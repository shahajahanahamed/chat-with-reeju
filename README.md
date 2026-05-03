# 🚀 Chat With Me (LLM-based Chat API)

## 📖 Overview

A FastAPI-based chat application powered by LLMs using Groq, designed with a scalable provider-based architecture.

---

## 📦 Tech Stack

| Area | Technology |
|---|---|
| Backend | FastAPI |
| LLM Provider | Groq |
| Config Management | Pydantic Settings |
| Dependency Manager | uv |
| Runtime | Python 3.11+ |
| Server | Uvicorn |
| Containerization | Docker + Docker Compose |

---

## 🏗️ Project Structure

```text
app/
├── api/
│   └── v1/
│       └── endpoints.py
├── core/
│   └── config.py
├── llm/
│   ├── llm_provider.py
│   ├── groq_provider.py
│   └── factory.py
├── services/
│   └── chat_service.py
├── prompt/
│   └── chat_prompt.py
└── main.py
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd chat-with-me
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
uv sync
```

### 4. Create Environment File

```bash
touch .env
```

### 5. Configure Environment Variables

```env
LLM_PROVIDER=groq

GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.1-8b-instant

LLM_TEMPERATURE=0.2
LLM_MAX_TOKENS=1000
```

---

## ▶️ Run Application Locally

```bash
uvicorn app.main:app --reload
```

---

## 🌐 Application URLs

| Name | URL |
|---|---|
| Application | http://127.0.0.1:8000 |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |

---

## 📡 API Endpoints

### Normal Chat API

```http
POST /api/v1/chat/
```

### Normal Chat Query Parameter

```text
user_query=hi
```

### Streaming Chat API

```http
POST /api/v1/chat/stream
```

### Streaming Chat Behavior

```text
Returns the LLM response chunk by chunk.
```

---

## 🧠 Architecture Overview

```text
ChatService → LLMProviderFactory → GroqProvider
```

---

## 🧩 Architecture Components

| Component | Responsibility |
|---|---|
| LLMProvider | Abstract contract for all LLM providers |
| GroqProvider | Groq-specific LLM implementation |
| LLMProviderFactory | Selects provider based on environment variable |
| ChatService | Handles chat business logic |
| Prompt Templates | Stores system and user prompts |
| FastAPI Endpoints | Exposes REST APIs |

---

## 🧩 Features

- Provider-based architecture
- Clean separation of concerns
- Streaming response support
- Non-streaming response support
- Prompt templating
- Environment-based configuration
- Docker support
- Easy provider extension

---

## 🐳 Docker Setup

### Build and Run

```bash
docker compose up --build
```

### Stop Containers

```bash
docker compose down
```

### Rebuild Without Cache

```bash
docker compose build --no-cache
```

---

## 🐳 Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir uv

COPY pyproject.toml uv.lock* ./

RUN uv sync --frozen --no-dev

COPY . .

EXPOSE 8000

CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

## 🐳 Docker Compose

```yaml
services:
  chat-with-me-api:
    build:
      context: .
      dockerfile: Dockerfile

    container_name: chat-with-me-api

    ports:
      - "8000:8000"

    env_file:
      - .env

    volumes:
      - .:/app

    command: uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

---

## 🐳 Docker Ignore

```text
.venv
__pycache__
*.pyc
.env
.git
.idea
.pytest_cache
.mypy_cache
.ruff_cache
```

---

## 🔌 Add New LLM Provider

### 1. Create Provider Class

```python
from app.llm.llm_provider import LLMProvider

class OpenAIProvider(LLMProvider):
    def generate_response(self, system_prompt: str, user_prompt: str) -> str:
        pass

    def stream_response(self, system_prompt: str, user_prompt: str):
        pass
```

### 2. Register Provider in Factory

```python
if provider == "openai":
    return OpenAIProvider()
```

---

## ⚠️ Common Issues

### Pydantic Field Annotation Error

```text
model-field-missing-annotation
```

### Fix

```python
LLM_MAX_TOKENS: int = 1000
```

---

### Module Not Found Error

```text
ModuleNotFoundError
```

### Fix

```bash
uvicorn app.main:app --reload
```

---

### Groq API Key Error

```text
No API key found
```

### Fix

```env
GROQ_API_KEY=your_groq_api_key
```

---

### Docker Build Error

```text
uv: command not found
```

### Fix

```dockerfile
RUN pip install --no-cache-dir uv
```

---

## 🔐 Security Notes

- Do not commit `.env`
- Do not expose API keys
- Revoke leaked API keys immediately
- Store secrets in environment variables for production

---

## 🚀 Future Enhancements

- Add OpenAI provider
- Add AWS Bedrock provider
- Add conversation memory
- Add RAG support
- Add authentication using JWT
- Add frontend using React or Next.js
- Add request and response logging
- Add centralized exception handling
- Add unit tests
- Add integration tests

---

## 👨‍💻 Author

```text
Reeju
Software Engineer
5+ Years Experience
```

---

## 📄 License

```text
No License
Personal Project
```
