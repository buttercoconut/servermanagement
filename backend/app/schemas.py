from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class ServerBase(BaseModel):
    hostname: str
    ip_address: str
    os: str
    cpu_cores: int
    memory_gb: int
    disk_gb: int
    status: Optional[str] = "active"

class ServerCreate(ServerBase):
    pass

class ServerRead(ServerBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class MonitoringDataBase(BaseModel):
    cpu_usage: float
    memory_usage: float
    disk_usage: float
    network_traffic: float

class MonitoringDataCreate(MonitoringDataBase):
    server_id: int

class MonitoringDataRead(MonitoringDataBase):
    id: int
    server_id: int
    timestamp: datetime

    class Config:
        orm_mode = True
