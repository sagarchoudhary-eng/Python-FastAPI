from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import Mapped

Base = declarative_base()

class Items(Base):
    __tablename__ = "items"

    number: Mapped[int] = Column(Integer, primary_key=True, index=True)
    name: Mapped[str] = Column(String)
    description: Mapped[str] = Column(String)
