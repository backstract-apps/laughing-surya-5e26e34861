

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-9f6d7cade4e648578949ed6316f8687b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU0NTc3ODUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2MTg3LWIxMDEtNzA4My1hOTRmLWYwYTQyNjQxZDVlZSJdfSwicnciOnsibnMiOlsiMDE5ZDYxODctYjEwMS03MDgzLWE5NGYtZjBhNDI2NDFkNWVlIl19fSwicmlkIjoiNmE0ZDk4ZDQtNGFmNS00ZDUwLWI2ZjAtOWQxNzNjM2I0YTMyIn0.RdMM2ZNj5cm5Ukp74lSlZVan7dYA0ePApv5M_JDK0QM0NBR6muK09XnFbMbeabNjrLzUzOxUWMYFA0OTxgm4BQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

