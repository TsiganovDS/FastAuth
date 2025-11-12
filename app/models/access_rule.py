from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base

class AccessRule(Base):
    __tablename__ = "access_rules"

    role_id = Column(Integer, ForeignKey("roles.id"), primary_key=True)
    resource_id = Column(Integer, ForeignKey("resources.id"), primary_key=True)
    permission_id = Column(Integer, ForeignKey("permissions.id"), primary_key=True)

    # Relationships (опционально для удобства)
    role = relationship("Role")
    resource = relationship("Resource")
    permission = relationship("Permission")