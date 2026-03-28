import os
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, MappedColumn, mapped_column
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy import Integer, String

POSTGRES_USER = os.getenv("POSTGRES_USER", 'swapi')
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", 'secret')
POSTGRES_HOST = os.getenv("POSTGRES_HOST", 'localhost')
POSTGRES_PORT = os.getenv("POSTGRES_PORT", '5431')
POSTGRES_DB = os.getenv("POSTGRES_DB", 'swapi')

PG_DSN = f"postgresql+asyncpg://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
engine = create_async_engine(PG_DSN)
BbSession = async_sessionmaker(bind=engine, expire_on_commit=False)

class Base(DeclarativeBase, AsyncAttrs):
    pass

class SwapiPeople(Base):
    __tablename__ = "swapi_people"
    id: MappedColumn[int] = mapped_column(Integer, primary_key=True)
    name: MappedColumn[str] = mapped_column(String, nullable=True)
    birth_year: MappedColumn[str] = mapped_column(String, nullable=True)
    eye_color: MappedColumn[str] = mapped_column(String, nullable=True)
    gender: MappedColumn[str] = mapped_column(String, nullable=True)
    hair_color: MappedColumn[str] = mapped_column(String, nullable=True)
    homeworld: MappedColumn[str] = mapped_column(String, nullable=True)
    mass: MappedColumn[str] = mapped_column(String, nullable=True)
    skin_color: MappedColumn[str] = mapped_column(String, nullable=True)

async def open_orm():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def close_orm():
    await engine.dispose()