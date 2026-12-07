from typing import TypedDict
from pydantic import BaseModel, Field

class SourceItem(TypedDict):
    id: str
    title: str
    url: str
    snippet: str

class ResearchState(TypedDict):
    topic: str
    queries: list[str]
    sources: list[SourceItem]
    draft: str
    critique_passed: bool
    critique_issues: list[str]
    revision_count: int

class PlannerOutput(BaseModel):
    queries: list[str] = Field(
        description="3 to 5 concise, non-overlapping web search queries covering the topic.",
        min_length=3,
        max_length=5,
    )

class CriticOutput(BaseModel):
    passed: bool = Field(
        description="True only if the draft answers the topic and every factual claim is supported by valid citations."
    )
    issues: list[str] = Field(
        default_factory=list,
        description="Specific actionable issues to fix. Empty list if passed is True.",
    )