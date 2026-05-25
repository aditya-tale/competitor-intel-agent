# Autonomous Competitor Intelligence Agent

> An AI-powered agent that autonomously scrapes competitor websites, stores intelligence in a vector database, and answers business questions using RAG (Retrieval-Augmented Generation).

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green?style=flat-square&logo=fastapi)
![LangChain](https://img.shields.io/badge/LangChain-1.x-orange?style=flat-square)
![Groq](https://img.shields.io/badge/LLM-Groq%20Llama%203.1-purple?style=flat-square)

---

## What It Does

This agent continuously monitors competitor websites and answers strategic business questions like:

- *"What pricing plans do our competitors offer?"*
- *"What are HubSpot's key features compared to Mailchimp?"*
- *"Have any competitors launched new products recently?"*

No manual research. No hallucinations. Just real-time intelligence from actual web data.

---

## Architecture

```
Competitor URLs
     │
     ▼
[Scraper] ──BeautifulSoup──► Clean Text
     │
     ▼
[Vector Store] ──Chroma + HuggingFace Embeddings──► Semantic Search
     │
     ▼
[RAG Agent] ──LangChain LCEL + Groq Llama 3.1──► Business Insights
     │
     ▼
[FastAPI REST] ──► /monitor  /ask  /digest
     │
     ▼
[Scheduler] ──APScheduler──► Auto-scrape every 24 hours
     │
     ▼
[Email Digest] ──SendGrid──► Weekly intelligence report
```

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| **API Framework** | FastAPI + Uvicorn |
| **LLM** | Groq (Llama 3.1 8B Instant) — free tier |
| **Orchestration** | LangChain 1.x (LCEL) |
| **Vector Database** | Chroma (local, persistent) |
| **Embeddings** | HuggingFace `all-MiniLM-L6-v2` (runs on CPU) |
| **Web Scraping** | BeautifulSoup4 + Requests |
| **Scheduling** | APScheduler (BackgroundScheduler) |
| **Email** | SendGrid API |
| **Deployment** | Docker + Railway |

---

## API Endpoints

### `POST /monitor`
Add a competitor URL for continuous monitoring.

```json
{
  "url": "https://hubspot.com/pricing/",
  "email": "you@company.com"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Now monitoring hubspot.com/pricing/",
  "chunks_stored": 47
}
```

---

### `POST /ask`
Ask any business intelligence question about monitored competitors.

```json
{
  "question": "What pricing plans do competitors offer?"
}
```

**Response:**
```json
{
  "answer": "HubSpot offers a Free tier, Starter at $20/month, Professional at $890/month, and Enterprise at $3,600/month. Mailchimp offers Free up to 500 contacts, Essentials starting at $13/month..."
}
```

---

### `POST /digest`
Trigger an email digest of the latest competitive intelligence.

```json
{
  "email": "you@company.com"
}
```

---

### `GET /health`
Health check endpoint.

---

## 🛠️ Local Setup

### Prerequisites
- Python 3.11+
- Groq API key (free at [console.groq.com](https://console.groq.com))
- SendGrid API key (free at [sendgrid.com](https://sendgrid.com))

### Installation

```bash
# 1. Clone the repo
git clone https://github.com/aditya-tale/competitor-intel-agent.git
cd competitor-intel-agent

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env with your API keys

# 5. Run the agent
python main.py
```

Visit **http://localhost:8000/docs** for the interactive Swagger UI.

---

## 🔐 Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
SENDGRID_API_KEY=your_sendgrid_api_key_here
SENDGRID_FROM_EMAIL=your_verified_sender@email.com
```

---

## 🐳 Docker

```bash
# Build
docker build -t competitor-intel-agent .

# Run
docker run -p 8000:8000 --env-file .env competitor-intel-agent
```

---

## 💡 Key Design Decisions

**Why LCEL over LangChain chains?**  
LangChain 1.x deprecated `RetrievalQA` and moved to LCEL (LangChain Expression Language). LCEL is more composable, easier to debug, and the modern standard going forward.

**Why Chroma for vector storage?**  
Chroma runs locally with zero infrastructure. Data persists to `./chroma_db` between restarts, making it ideal for a self-hosted agent.

**Why Groq?**  
Groq's inference is extremely fast (100+ tokens/second) and offers a generous free tier — perfect for an always-on monitoring agent.

**Why HuggingFace embeddings locally?**  
No API costs, no rate limits, runs on CPU. The `all-MiniLM-L6-v2` model is small (~80MB) but powerful enough for semantic search over web content.

---

## 📈 Use Cases

- **SaaS companies** tracking competitor pricing changes
- **Product managers** monitoring feature announcements
- **Sales teams** getting competitive battlecards automatically
- **Startups** watching market leaders for positioning signals

---

## 🗺️ Roadmap

- [ ] Slack/Teams integration for real-time alerts
- [ ] Competitor comparison reports (PDF export)
- [ ] Change detection — alert only when new content appears
- [ ] Multi-language support
- [ ] Dashboard UI (React frontend)

---

## 👤 Author

**Aditya Tale** — AI Integration Engineer  
[LinkedIn](https://linkedin.com/in/https://www.linkedin.com/in/aditya-tale-8a2243396/) | [GitHub](https://github.com/aditya-tale)

---

## 📄 License

MIT License — feel free to use and modify.