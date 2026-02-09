from __future__ import annotations
from pydantic import BaseModel, Field
from typing import Any, Literal

class Table(BaseModel):
    name: str
    columns: list[str]
    rows: list[list[Any]]

class ChartSeries(BaseModel):
    name: str
    y: str = Field(description="Field name used as y-value")

class Chart(BaseModel):
    type: Literal["line", "bar", "area"]
    title: str
    x: str = Field(description="Field name used as x-axis")
    data: list[dict[str, Any]] = Field(description="Array of records (dicts)")
    series: list[ChartSeries]

class KPI(BaseModel):
    label: str
    value: float | int | str
    unit: str | None = None

class ChatResponse(BaseModel):
    text: str
    request_id: str
    session_id: str | None = None
    tables: list[Table] = Field(default_factory=list)
    charts: list[Chart] = Field(default_factory=list)
    kpis: list[KPI] = Field(default_factory=list)
    followups: list[str] = Field(default_factory=list)
