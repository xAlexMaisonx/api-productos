from sqlmodel import SQLModel, create_engine, Session

sqlite_url = "sqlite:///./base_datos.db"
engine = create_engine(sqlite_url, echo=False)

def crear_tablas():
    SQLModel.metadata.create_all(engine)

def obtener_sesion():
    with Session(engine) as session:
        yield session