

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-2934e8b9e1d445a0bf6d923f166e9f59-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU2NzA4NTUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2ZTNhLWU5MDEtNzM0YS1iNDM1LTI5NDJkYzQxYjNjMCJdfSwicnciOnsibnMiOlsiMDE5ZDZlM2EtZTkwMS03MzRhLWI0MzUtMjk0MmRjNDFiM2MwIl19fSwicmlkIjoiYjQwNDdhNmQtYTEyMS00ZWIxLThiMTAtNDBkZWFjM2Q0YjVjIn0.sMfK5OPShi_AqzXfygoheuQ1op7tP4IJ0uR7P75cQz5VkO24zi6YlfG7OsiT6afAwC7Wm5FG90VCSVq_EulPCw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

