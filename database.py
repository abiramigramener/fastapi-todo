from sqlalchemy import create_engine;
# create_engine is it provides a source of database connectivity and behavior.
from sqlalchemy.orm import sessionmaker, declarative_base;
# sessionmaker  ==> each session lets you talk to the database and represents a "holding zone" for all the objects which you’ve loaded or associated with it during its lifespan. It also manages the transactions.
# declarative_base ==> base class for your ORM models. It provides a way to define your database tables and their relationships using Python classes.
from dotenv import load_dotenv;
import os;
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False)
Base = declarative_base()