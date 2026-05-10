# schemas.py
from pydantic import BaseModel, Field
from typing import Optional

class ServerBase(BaseModel):
    hostname: str
    ip_address: str
    os: str
    cpu_cores: int
    memory_gb: int
    disk_gb: int
    status: bool = True

class ServerCreate(ServerBase):
    pass

class ServerUpdate(BaseModel):
    hostname: Optional[str] = None
    ip_address: Optional[str] = None
    os: Optional[str] = None
    cpu_cores: Optional[int] = None
    memory_gb: Optional[int] = None
    disk_gb: Optional[int] = None
    status: Optional[bool] = None

class ServerInDB(ServerBase):
    id: int

    class Config:
        orm_mode = True
