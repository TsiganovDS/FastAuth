from sqlalchemy import Column, Integer, String
from ..database import Base

class Resource(Base):
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)  # users, articles, settings
    description = Column(String(255))