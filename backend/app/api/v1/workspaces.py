from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_workspace_member
from app.db.models import User, Workspace, WorkspaceMember
from app.db.session import get_db
from app.schemas.workspace import WorkspaceCreate, WorkspaceRead, WorkspaceUpdate

router = APIRouter(prefix="/workspaces", tags=["Workspaces"])


@router.get("", response_model=list[WorkspaceRead])
def list_workspaces(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[Workspace]:
    return db.query(Workspace).join(WorkspaceMember, WorkspaceMember.workspace_id == Workspace.id).filter(WorkspaceMember.user_id == user.id).order_by(Workspace.created_at.desc()).all()


@router.post("", response_model=WorkspaceRead, status_code=status.HTTP_201_CREATED)
def create_workspace(payload: WorkspaceCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Workspace:
    workspace = Workspace(name=payload.name.strip(), description=payload.description, owner_id=user.id)
    db.add(workspace)
    db.flush()
    db.add(WorkspaceMember(workspace_id=workspace.id, user_id=user.id, role="owner"))
    db.commit()
    db.refresh(workspace)
    return workspace


@router.get("/{workspace_id}", response_model=WorkspaceRead)
def get_workspace(workspace_id: str, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Workspace:
    get_workspace_member(db, workspace_id, user.id)
    workspace = db.get(Workspace, workspace_id)
    if workspace is None:
        raise HTTPException(status_code=404, detail="Workspace not found.")
    return workspace


@router.patch("/{workspace_id}", response_model=WorkspaceRead)
def update_workspace(workspace_id: str, payload: WorkspaceUpdate, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Workspace:
    membership = get_workspace_member(db, workspace_id, user.id)
    if membership.role not in {"owner", "admin"}:
        raise HTTPException(status_code=403, detail="Workspace administrator permission required.")
    workspace = db.get(Workspace, workspace_id)
    if workspace is None:
        raise HTTPException(status_code=404, detail="Workspace not found.")
    changes = payload.model_dump(exclude_unset=True)
    if "name" in changes and changes["name"] is None:
        raise HTTPException(status_code=422, detail="Workspace name cannot be null.")
    for field, value in changes.items():
        setattr(workspace, field, value)
    db.commit()
    db.refresh(workspace)
    return workspace
