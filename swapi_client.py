import asyncio
import httpx

BASE_URL = "https://www.swapi.tech/api/people"


async def fetch_person(client: httpx.AsyncClient, person_id: int) -> dict | None:
    """
    Загружает одного персонажа по ID.
    Возвращает словарь с нужными полями или None.
    """
    response = await client.get(f"{BASE_URL}/{person_id}", timeout=10)

    # Если персонаж не найден — выходим
    if response.status_code != 200:
        return None

    data = response.json()

    if data.get("message") != "ok":
        return None

    props = data["result"]["properties"]

    # Формируем словарь для сохранения в БД
    return {
        "id": person_id,
        "name": props["name"],
        "birth_year": props["birth_year"],
        "eye_color": props["eye_color"],
        "gender": props["gender"],
        "hair_color": props["hair_color"],
        "homeworld": props["homeworld"],
        "mass": props["mass"],
        "skin_color": props["skin_color"],
    }


async def fetch_all_people() -> list[dict]:
    """
    Асинхронно загружает всех персонажей.
    """
    people = []

    async with httpx.AsyncClient() as client:
        # Создаём задачи для диапазона ID
        tasks = [fetch_person(client, i) for i in range(1, 100)]

        # Получаем результаты по мере готовности
        for coro in asyncio.as_completed(tasks):
            person = await coro
            if person:
                people.append(person)

    return people