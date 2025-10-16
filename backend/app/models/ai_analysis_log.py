from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.types import DECIMAL

Base = declarative_base()

class AnalysisLog(Base):
    __tablename__ = "ai_analysis_log"

    id = Column(Integer, primary_key=True)
    image_path = Column(String(255))
    success = Column(Boolean, nullable=False)
    message = Column(String(255))
    class_ = Column("class", Integer)
    confidence = Column(DECIMAL(5, 4))
    request_timestamp = Column(DateTime(timezone=False))
    response_timestamp = Column(DateTime(timezone=False))