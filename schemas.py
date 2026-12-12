from typing import List, Optional, Literal
from pydantic import BaseModel, Field


class ActionItem(BaseModel):
    task: str = Field(description="What needs to be done")
    owner: Optional[str] = Field(default=None, description="Person responsible. null if nobody was named.")
    deadline: Optional[str] = Field(default=None, description="Deadline as YYYY-MM-DD. null if no deadline was stated.")
    priority: Literal["high", "medium", "low"]


class Risk(BaseModel):
    issue: str
    severity: Literal["high", "medium", "low"]


class MeetingSummary(BaseModel):
    title: str
    decisions: List[str]
    action_items: List[ActionItem]
    risks: List[Risk]