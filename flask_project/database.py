from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# ─── SQLite Database (Development) ─────────────────────────────────────────────
# For production with SQL Server, use the commented connection string below

# SQLite (recommended for development - no setup needed)
DATABASE_URL = "sqlite:///./tasks.db"
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=True
)

# Uncomment below for SQL Server (requires SQL Server running and ODBC configured):
# SERVER   = "DESKTOP-3JUHJNC\SQLEXPRESS"
# DATABASE = "Tasks_db"
# CONNECTION_STRING = (
#     "mssql+pyodbc:///?odbc_connect="
#     "DRIVER={ODBC Driver 18 for SQL Server};"
#     f"SERVER={SERVER};DATABASE={DATABASE};"
#     "Trusted_Connection=yes;"
#     "TrustServerCertificate=yes;"
# )
# engine = create_engine(CONNECTION_STRING, echo=True)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()