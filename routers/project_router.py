from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Project
from schemas import ProjectCreate, ProjectUpdate, ProjectResponse
from dependencies import get_current_user

router = APIRouter(prefix="/api/v1/projects")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE PROJECT
@router.post("/", response_model=ProjectResponse)
def create_project(
    project: ProjectCreate,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    new_project = Project(
        title=project.title,
        description=project.description,
        owner_id=user["user_id"]
    )

    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return new_project


# LIST PROJECTS
@router.get("/", response_model=list[ProjectResponse])
def list_projects(
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if user["role"] in ["admin", "manager"]:
        return db.query(Project).filter(Project.is_deleted == False).all()

    return db.query(Project).filter(
        Project.owner_id == user["user_id"],
        Project.is_deleted == False
    ).all()


# UPDATE PROJECT
@router.put("/{project_id}", response_model=ProjectResponse)
def update_project(
    project_id: str,
    project: ProjectUpdate,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    db_project = db.query(Project).filter(
        Project.id == project_id,
        Project.is_deleted == False
    ).first()

    if not db_project:
        raise HTTPException(status_code=404, detail="Project not found")

    # USER role can update only own project
    if user["role"] == "user" and db_project.owner_id != user["user_id"]:
        raise HTTPException(status_code=403, detail="Not allowed")

    # STATUS TRANSITION VALIDATION
    if project.status:

        if db_project.status == "draft" and project.status != "active":
            raise HTTPException(
                status_code=400,
                detail="draft can only move to active"
            )

        if db_project.status == "active" and project.status != "archived":
            raise HTTPException(
                status_code=400,
                detail="active can only move to archived"
            )

    # UPDATE FIELDS
    if project.title is not None:
        db_project.title = project.title

    if project.description is not None:
        db_project.description = project.description

    if project.status is not None:
        db_project.status = project.status

    db.commit()
    db.refresh(db_project)

    return db_project


# DELETE PROJECT
@router.delete("/{project_id}")
def delete_project(
    project_id: str,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Only admin can delete")

    project = db.query(Project).get(project_id)

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    project.is_deleted = True
    db.commit()

    return {"message": "Project deleted"} 