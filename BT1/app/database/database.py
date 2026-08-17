from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/devConnect_db"

engine = create_engine(DATABASE_URL)

sessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

BASE = declarative_base()


def get_db():
    try:
        db = sessionLocal()
        yield db
    finally:
        db.close()
