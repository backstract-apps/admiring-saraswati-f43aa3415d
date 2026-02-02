

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-7a787da1f45e459cad31d91f63c868d9-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njk2MDg5NDksInAiOnsicm9hIjp7Im5zIjpbIjAxNzgzNTdiLTBlMzctNGY3Yi1hMzA4LTc1OTU2MTg3YTAxMSJdfSwicnciOnsibnMiOlsiMDE3ODM1N2ItMGUzNy00ZjdiLWEzMDgtNzU5NTYxODdhMDExIl19fSwicmlkIjoiZjI3NjY1NmQtNDA0NC00NTUxLWJhYmEtY2Q4YWJmNzVkZGRlIn0.9Opn-N5-bskBEq-JNHkPkU8o0GrN97fkTAjhp-Y5RQSC1Wgb-V3wbswy-b9tzbkX-E5uPUPjHgyps1XDLQs9BQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

