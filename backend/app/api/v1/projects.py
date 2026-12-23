from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_workspace_member
from app.db.models import Project, User
from app.db.session import get_db
from app.schemas.project import ProjectCreate, ProjectRead, ProjectUpdate

router = APIRouter(tags=["Projects"])


@router.get("/workspaces/{workspace_id}/projects", response_model=list[ProjectRead])
def list_projects(workspace_id: str, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[Project]:
    get_workspace_member(db, workspace_id, user.id)
    return db.query(Project).filter_by(workspace_id=workspace_id).order_by(Project.created_at.desc()).all()


@router.post("/workspaces/{workspace_id}/projects", response_model=ProjectRead, status_code=status.HTTP_201_CREATED)
def create_project(workspace_id: str, payload: ProjectCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Project:
    membership = get_workspace_member(db, workspace_id, user.id)
    if membership.role not in {"owner", "admin", "developer"}:
        raise HTTPException(status_code=403, detail="Project creation permission required.")
    project = Project(workspace_id=workspace_id, created_by=user.id, name=payload.name.strip(), description=payload.description)
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


@router.get("/projects/{project_id}", response_model=ProjectRead)
def get_project(project_id: str, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Project:
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found.")
    get_workspace_member(db, project.workspace_id, user.id)
    return project


@router.patch("/projects/{project_id}", response_model=ProjectRead)
def update_project(project_id: str, payload: ProjectUpdate, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Project:
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found.")
    membership = get_workspace_member(db, project.workspace_id, user.id)
    if membership.role not in {"owner", "admin", "developer"}:
        raise HTTPException(status_code=403, detail="Project update permission required.")
    changes = payload.model_dump(exclude_unset=True)
    if any(field in changes and changes[field] is None for field in ("name", "status")):
        raise HTTPException(status_code=422, detail="Project name and status cannot be null.")
    for field, value in changes.items():
        setattr(project, field, value)
    db.commit()
    db.refresh(project)
    return project
