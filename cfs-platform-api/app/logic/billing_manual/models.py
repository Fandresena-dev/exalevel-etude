from datetime import datetime
from sqlalchemy import Column, Integer, Nullable, String, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class BillingManual(Base):
    __tablename__ = 't_billing_manual'

    id = Column(Integer, primary_key=True, autoincrement=True)
    country = Column(String, nullable=False)
    event_id = Column(String, nullable=False)
    event_detail = Column(JSONB, nullable=False)
    file_metadata_id = Column(Integer, nullable=False)

    def __repr__(self):
        return f"<Event(id={self.id}, country='{self.country}', event_id='{self.event_id}')>"
    
class BillingManualChange(Base):
    __tablename__ = "t_billing_manual_change"

    id = Column(Integer, primary_key=True)
    manual_id = Column(Integer, nullable=False)
    event_id = Column(String, nullable=False)
    modified_fields = Column(JSONB, nullable=False)
    modified_by = Column(String, nullable=False)
    modified_at = Column(DateTime, default=datetime.utcnow)
