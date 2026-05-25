from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List
from contextlib import asynccontextmanager

from scraper import scrape_url
from vectorstore import add_to_store
from agent import get_insights
from scheduler import start_scheduler, add_url_to_monitor, set_digest_email
from emailer import send_digest


@asynccontextmanager
async def lifespan(app: FastAPI):
    start_scheduler()
    yield

app = FastAPI(
    title="Competitor Intelligence Agent",
    description="AI-powered competitor monitoring",
    version="1.0.0",
    lifespan=lifespan
)


class MonitorRequest(BaseModel):
    urls: List[str]
    email: str = None

class QueryRequest(BaseModel):
    question: str

class DigestRequest(BaseModel):
    email: str


@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <html>
    <body style="font-family:Arial;max-width:700px;margin:50px auto;padding:20px;">
        <h1>Competitor Intelligence Agent</h1>
        <p>Your AI competitor monitoring system is running.</p>
        <p><a href="/docs">Click here to open the API interface</a></p>
    </body>
    </html>
    """

@app.get("/health")
async def health():
    return {"status": "running"}


@app.post("/monitor")
async def start_monitoring(data: MonitorRequest):
    results = []
    for url in data.urls:
        content = scrape_url(url)
        if content:
            add_to_store(url, content)
            add_url_to_monitor(url)
            results.append({"url": url, "status": "success"})
        else:
            results.append({"url": url, "status": "failed"})
    if data.email:
        set_digest_email(data.email)
    return {"message": f"Processed {len(data.urls)} URLs", "results": results}


@app.post("/ask")
async def ask_question(data: QueryRequest):
    answer = get_insights(data.question)
    return {"question": data.question, "answer": answer}


@app.post("/digest")
async def send_email_digest(data: DigestRequest):
    summary = get_insights(
        "Give a comprehensive summary of all competitor info, products, pricing, and key content."
    )
    success = send_digest(data.email, summary)
    if success:
        return {"status": "success", "message": f"Digest sent to {data.email}"}
    raise HTTPException(status_code=500, detail="Email failed")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)