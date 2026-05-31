from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request

from app.rag import (
    ingest_documents,
    retrieve_context
)

from app.llm import generate_answer
from app.agent import route_question


app = FastAPI(
    title="Healthcare AI Assistant"
)
templates = Jinja2Templates(
    directory="app/templates"
)

class QuestionRequest(BaseModel):
    question: str


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.post("/ingest")
def ingest():

    return ingest_documents()


@app.post("/ask")
def ask(
    request: QuestionRequest
):

    tool_response = route_question(
        request.question
    )

    if tool_response:

        return tool_response

    retrieved = retrieve_context(
        request.question
    )

    documents = retrieved["documents"][0]

    context = "\n".join(documents)

    answer = generate_answer(
        request.question,
        context
    )

    sources = []

    if "metadatas" in retrieved:

        for meta in retrieved["metadatas"][0]:

            sources.append(
                meta["source"]
            )

    return {
        "answer": answer,
        "sources": sources
    }
@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )