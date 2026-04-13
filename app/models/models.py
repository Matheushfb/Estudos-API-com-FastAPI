from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.orm import declarative_base


db = create_engine('sqlite:///database.db')

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, nullable=False)
    password = Column(String)
    ativo = Column(Boolean)
    admin = Column(Boolean, default=False)
    ativo = Column(Boolean)

    def __init__(self, name, email, password, admin=False, ativo=True):
        self.name = name
        self.email = email
        self.password = password
        self.admin = admin
        self.ativo = ativo