import datetime
import enum
import uuid

from sqlalchemy import String, DateTime, Enum, Uuid
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase


class Base(DeclarativeBase):
    pass

class Status(enum.Enum) :
    CREATED = 'CREATED'
    DELETED = 'DELETED'


class TabledDeployment(Base):
    __tablename__ = "db1"
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    db_name: Mapped[str] = mapped_column(String(50))
    status: Mapped[Status] = mapped_column(Enum(Status))
    username: Mapped[str] = mapped_column(String(50))
    creation_time: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.now())
