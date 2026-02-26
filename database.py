from sqlmodel import create_engine, Session, SQLModel

DATABASE_URL = "sqlite:///recipes.db"

engine = create_engine(DATABASE_URL)


def create_tables():
    SQLModel.metadata.create_all(engine)


def get_db():
    with Session(engine) as session:
        yield session
