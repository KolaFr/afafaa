import asyncio
import aiohttp
from itertools import batched
from sqlalchemy.dialects.postgresql import insert

from db import BbSession, SwapiPeople, open_orm, close_orm

MAX_REQUESTS = 5

async def get_person(person_id: int, http_session: aiohttp.ClientSession):
    response = await http_session.get(f"https://www.swapi.tech/api/people/{person_id}/")
    if response.status == 404:
        return None
    json_data = await response.json()
    props = json_data["result"]["properties"]
    return {
        "id": person_id,
        "name": props.get("name"),
        "birth_year": props.get("birth_year"),
        "eye_color": props.get("eye_color"),
        "gender": props.get("gender"),
        "hair_color": props.get("hair_color"),
        "homeworld": props.get("homeworld"),
        "mass": props.get("mass"),
        "skin_color": props.get("skin_color"),
    }

async def main():
    await open_orm()
    async with aiohttp.ClientSession() as http_session:
        for batch in batched(range(1, 101), MAX_REQUESTS):
            tasks = [get_person(pid, http_session) for pid in batch]
            results = [r for r in await asyncio.gather(*tasks) if r]
            if results:
                async with BbSession() as session:
                    await session.execute(insert(SwapiPeople).on_conflict_do_nothing(), results)
                    await session.commit()
    await close_orm()
asyncio.run(main())