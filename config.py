from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()

db_url = (
    f"postgresql://{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)
engine=create_engine(db_url)
session=sessionmaker(autoflush=False,autocommit=False,bind=engine)  #this is the connection in this sessionlocal is a varible and sessionmaker is imported from sqlalchemy