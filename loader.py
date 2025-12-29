from sqlalchemy.dialects.postgresql import insert
from database import AsyncSessionLocal
from models import Person
from swapi_client import fetch_all_people


async def load_people():
    """
    1. Загружает персонажей из SWAPI
    2. Сохраняет их в PostgreSQL
    """
    people = await fetch_all_people()

    async with AsyncSessionLocal() as session:
        async with session.begin():
            # PostgreSQL-специфичный bulk insert
            stmt = insert(Person).values(people)

            # Если запись с таким id уже существует — пропускаем
            stmt = stmt.on_conflict_do_nothing(index_elements=["id"])

            await session.execute(stmt)
