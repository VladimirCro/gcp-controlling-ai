from fastapi import APIRouter, Request
from pydantic import BaseModel
from app.schemas.response import ChatResponse, Table, Chart, ChartSeries, KPI

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None

@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, request: Request) -> ChatResponse:
    # prefer header session_id, fallback to body
    if not getattr(request.state, "session_id", None) and req.session_id:
        request.state.session_id = req.session_id

    # dummy data - kasnije ovo puni BigQuery + RAG
    table = Table(
        name="Variance by Month",
        columns=["month", "actual", "plan", "variance"],
        rows=[
            ["2026-01", 120000, 115000, 5000],
            ["2026-02", 130000, 125000, 5000],
        ],
    )

    chart = Chart(
        type="line",
        title="Actual vs Plan (Monthly)",
        x="month",
        data=[
            {"month": "2026-01", "actual": 120000, "plan": 115000},
            {"month": "2026-02", "actual": 130000, "plan": 125000},
        ],
        series=[ChartSeries(name="Actual", y="actual"), ChartSeries(name="Plan", y="plan")],
    )

    kpis = [
        KPI(label="YTD Variance", value=10000, unit="EUR"),
        KPI(label="Top Driver", value="Rentals"),
    ]

    return ChatResponse(
        text=f"Zaprimio sam upit: '{req.message}'. Ovo je demo payload (tablica+graf).",
        request_id=request.state.request_id,
        session_id=request.state.session_id,
        tables=[table],
        charts=[chart],
        kpis=kpis,
        followups=["Želiš prikaz po BU?", "Da li da usporedim FC vs PY?"],
    )
