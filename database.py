

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-cd823f86958e42418cec7e2c1ef7cc98-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY1OTA5NjIsInAiOnsicm9hIjp7Im5zIjpbImQ0Nzc1MjZhLWMyZjAtNDE5ZC1hOTBiLTY1ZGVlYjZiODI4YSJdfSwicnciOnsibnMiOlsiZDQ3NzUyNmEtYzJmMC00MTlkLWE5MGItNjVkZWViNmI4MjhhIl19fSwicmlkIjoiMDA0YTFkNzMtNDQ1NC00NTc5LWE5MWQtNzYwNGRlYjliNTA0In0.xK-P_l31DTd6Ho4NkJmJFROeA_FK8yc9XaY0ar8bMfzSyEfcBkbDdKxeybsXv-bt514zq2O2uSu2n274gZxyAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

