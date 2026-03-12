from sqlalchemy import Column, Integer, String
from sqlalchemy.dialects.postgresql import JSONB
from app.util.database import Base

class Log(Base):
    __tablename__ = "t_log"

    id = Column(Integer, primary_key=True, index=True)
    message = Column(JSONB, nullable=False)
