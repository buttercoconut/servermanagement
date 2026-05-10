# services.py
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.exc import NoResultFound

from .models import Server
from .schemas import ServerCreate, ServerUpdate, ServerInDB

async def get_server(db: AsyncSession, server_id: int) -> Server:
    result = await db.execute(select(Server).where(Server.id == server_id))
    server = result.scalar_one_or_none()
    if not server:
        raise NoResultFound(f"Server {server_id} not found")
    return server

async def get_servers(db: AsyncSession, skip: int = 0, limit: int = 100) -> List[Server]:
    result = await db.execute(select(Server).offset(skip).limit(limit))
    return result.scalars().all()

async def create_server(db: AsyncSession, server_in: ServerCreate) -> Server:
    server = Server(**server_in.dict())
    db.add(server)
    await db.commit()
    await db.refresh(server)
    return server

async def update_server(db: AsyncSession, server_id: int, server_in: ServerUpdate) -> Server:
    server = await get_server(db, server_id)
    for field, value in server_in.dict(exclude_unset=True).items():
        setattr(server, field, value)
    await db.commit()
    await db.refresh(server)
    return server

async def delete_server(db: AsyncSession, server_id: int) -> None:
    server = await get_server(db, server_id)
    await db.delete(server)
    await db.commit()
