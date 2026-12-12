import os

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQL_DB_URL = os.getenv('SQL_DATABASE_URL', 'sqlite:///database.db')
engine = create_engine(SQL_DB_URL, connect_args={'check_same_thread': False})
session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class NotBaseError(Exception):
    def __init__(self, message):
        self.message = message
