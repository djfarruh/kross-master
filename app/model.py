from sqlalchemy import (create_engine, Column, Integer, String,
                        and_, NUMERIC, or_)
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("postgresql://postgres:1@localhost:5432/postgres",
                       echo=True)
Session = sessionmaker(bind=engine, autoflush=False,autocommit=False)
db = Session
Base = declarative_base()


class Contact(Base):
    __tablename__ = "contact"
    id = Column(Integer, primary_key=True, autoincrement=True)
    fullname = Column(String, nullable=False)
    email = Column(String, nullable=False)
    text = Column(String)

Session = sessionmaker(engine)
session = Session()

Base.metadata.create_all(engine)
