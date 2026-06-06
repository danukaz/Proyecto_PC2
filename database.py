from sqlmodel import SQLModel, Session, create_engine

DATABASE_URL = "sqlite:///pokedex.db"

engine = create_engine(DATABASE_URL, echo=True)


def create_db() -> None:
    SQLModel.metadata.create_all(engine)


def get_session() -> Session:
    return Session(engine)
