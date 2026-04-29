

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-04db91f3e6f84ef0a990ff6f475631c3-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzcyOTQ5NDYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRjZjA4LWE4MDEtN2UyYS1hZTFiLTgzMzVlYTcxNjQwZCJdfSwicnciOnsibnMiOlsiMDE5ZGNmMDgtYTgwMS03ZTJhLWFlMWItODMzNWVhNzE2NDBkIl19fSwicmlkIjoiMDE0NzZjYzctODViMi00ODBhLTliNmMtYmMzYzc2OGEyZjc0In0.jUuQCRJNwF03fEVyWhEhca5Jw77wwDjSej7CrHuQRYqemk-1bgYB_oJXMtxXXCgKqkJQIwFpgFScW3GRbrVFAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

