from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from . import models, schemas, services
from .dependencies import get_db, get_current_user

router = APIRouter(prefix="/servers", tags=["servers"])

@router.post("/", response_model=schemas.ServerRead)
async def create_server(server: schemas.ServerCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized")
    return await services.ServerService.create_server(db, server)

@router.get("/", response_model=List[schemas.ServerRead])
async def list_servers(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return await services.ServerService.list_servers(db)

@router.get("/{server_id}", response_model=schemas.ServerRead)
async def get_server(server_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return await services.ServerService.get_server(db, server_id)

@router.put("/{server_id}", response_model=schemas.ServerRead)
async def update_server(server_id: int, server: schemas.ServerCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized")
    return await services.ServerService.update_server(db, server_id, server)

@router.delete("/{server_id}")
async def delete_server(server_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized")
    await services.ServerService.delete_server(db, server_id)
    return {"detail": "Server deleted"}
