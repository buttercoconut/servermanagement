# routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import NoResultFound

from .schemas import ServerCreate, ServerUpdate, ServerInDB
from .services import (
    create_server,
    delete_server,
    get_server,
    get_servers,
    update_server,
)

# Dependency placeholder for DB session
async def get_db() -> AsyncSession:
    # In real app, provide async session via dependency injection
    raise NotImplementedError("DB session dependency not implemented yet")

router = APIRouter(prefix="/servers", tags=["servers"])

@router.get("/", response_model=List[ServerInDB])
async def read_servers(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    try:
        servers = await get_servers(db, skip=skip, limit=limit)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return servers

@router.post("/", response_model=ServerInDB, status_code=status.HTTP_201_CREATED)
async def create_server_endpoint(server_in: ServerCreate, db: AsyncSession = Depends(get_db)):
    try:
        server = await create_server(db, server_in)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    return server

@router.get("/{server_id}", response_model=ServerInDB)
async def read_server(server_id: int, db: AsyncSession = Depends(get_db)):
    try:
        server = await get_server(db, server_id)
    except NoResultFound:
        raise HTTPException(status_code=404, detail="Server not found")
    return server

@router.put("/{server_id}", response_model=ServerInDB)
async def update_server_endpoint(server_id: int, server_in: ServerUpdate, db: AsyncSession = Depends(get_db)):
    try:
        server = await update_server(db, server_id, server_in)
    except NoResultFound:
        raise HTTPException(status_code=404, detail="Server not found")
    return server

@router.delete("/{server_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_server_endpoint(server_id: int, db: AsyncSession = Depends(get_db)):
    try:
        await delete_server(db, server_id)
    except NoResultFound:
        raise HTTPException(status_code=404, detail="Server not found")
    return None
