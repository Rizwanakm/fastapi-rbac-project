from sqlalchemy import Column, String, Boolean, Enum, ForeignKey
from sqlalchemy.orm import relationship
import uuid
import enum
from database import Base

class RoleEnum(str, enum.Enum):
    admin = "admin"
    manager = "manager"
    user = "user"

class StatusEnum(str, enum.Enum):
    draft = "draft"
    active = "active"
    archived = "archived"

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True)
    password_hash = Column(String)
    role = Column(Enum(RoleEnum))
    is_active = Column(Boolean, default=True)

class Project(Base):
    __tablename__ = "projects"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String)
    description = Column(String)
    status = Column(Enum(StatusEnum), default="draft")
    owner_id = Column(String, ForeignKey("users.id"))
    is_deleted = Column(Boolean, default=False)

    owner = relationship("User")
    
    