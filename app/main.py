from fastapi import FastAPI

from app.models import TicketRequest, TicketResponse
from app.classifier import classify

app = FastAPI(title="QueueStorm API", version="1.0.0")


@app.get("/")
def root():
    return {"message": "QueueStorm API is running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/sort-ticket", response_model=TicketResponse)
def sort_ticket(ticket: TicketRequest):
    return classify(ticket.ticket_id, ticket.message)