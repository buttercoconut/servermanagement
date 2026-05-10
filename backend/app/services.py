from sqlalchemy.orm import Session
from . import models, schemas

class ServerService:
    @staticmethod
    async def create_server(db: Session, server: schemas.ServerCreate):
        db_server = models.Server(**server.dict())
        db.add(db_server)
        db.commit()
        db.refresh(db_server)
        return db_server

    @staticmethod
    async def list_servers(db: Session):
        return db.query(models.Server).all()

    @staticmethod
    async def get_server(db: Session, server_id: int):
        server = db.query(models.Server).filter(models.Server.id == server_id).first()
        if not server:
            raise Exception("Server not found")
        return server

    @staticmethod
    async def update_server(db: Session, server_id: int, server: schemas.ServerCreate):
        db_server = db.query(models.Server).filter(models.Server.id == server_id).first()
        if not db_server:
            raise Exception("Server not found")
        for key, value in server.dict().items():
            setattr(db_server, key, value)
        db.commit()
        db.refresh(db_server)
        return db_server

    @staticmethod
    async def delete_server(db: Session, server_id: int):
        db_server = db.query(models.Server).filter(models.Server.id == server_id).first()
        if not db_server:
            raise Exception("Server not found")
        db.delete(db_server)
        db.commit()

class MonitoringService:
    # Placeholder for SNMP collection logic
    pass
