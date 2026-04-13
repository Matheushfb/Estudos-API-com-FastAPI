from app.models.models import db
from sqlalchemy.orm import sessionmaker

def get_session() -> Generator[Session, None, None]:
    session = sessionmaker(bind=db.engine)
    session = session()
    try:
        yield session
    finally:
        session.close()