from sqlalchemy import Column, Integer, String, Text
from app.database import Base

class Person(Base):
    __tablename__ = "persons"

    id = Column(Integer, primary_key=True, index=True)
    cuil = Column(String, index=True, nullable=False)
    encoding = Column(Text, nullable=False) 
