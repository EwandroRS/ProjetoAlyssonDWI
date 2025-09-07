
# Libs Import
import sqlalchemy as sqla
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base


# Configs Import
from pmProject.Config.config import settings



Base = declarative_base()


engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if settings.DATABASE_URL.startswith("sqlite") else {},
    echo=True
)


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def getDatabase():
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()
