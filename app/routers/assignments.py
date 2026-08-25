"""All /assignments endpoints, organized separately from main.py.
Storage is a plain in-memory list - data resets when the server restarts.
"""
from fastapi import APIRouter, HTTPException

from app.models import AssignmentCreate, AssignmentRead

router = APIRouter(prefix="/assignments", tags=["assignments"])

assignments: list[dict] = []
next_id = 1


@router.get("", response_model=list[AssignmentRead], summary="List assignments")
def list_assignments():
    return assignments


@router.get("/{assignment_id}", response_model=AssignmentRead,
            summary="Get one assignment by id")
def get_assignment(assignment_id: int):
    for a in assignments:
        if a["id"] == assignment_id:
            return a
    raise HTTPException(404, f"No assignment with id {assignment_id}")


@router.post("", response_model=AssignmentRead, status_code=201,
             summary="Create an assignment")
def create_assignment(payload: AssignmentCreate):
    global next_id
    assignment = payload.model_dump()
    assignment["id"] = next_id
    next_id += 1
    assignments.append(assignment)
    return assignment


@router.delete("/{assignment_id}", status_code=204, summary="Delete an assignment")
def delete_assignment(assignment_id: int):
    for a in assignments:
        if a["id"] == assignment_id:
            assignments.remove(a)
            return
    raise HTTPException(404, f"No assignment with id {assignment_id}")
