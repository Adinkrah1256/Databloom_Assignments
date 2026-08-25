"""Data shape for the Assignment resource."""
from datetime import date
from pydantic import BaseModel, Field


class AssignmentCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)   # constraint 1: length
    due_date: date = Field(...)                          # constraint 2: required
    done: bool = False


class AssignmentRead(AssignmentCreate):
    id: int
