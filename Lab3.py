import asyncio
import aiohttp

async def fetch_temperature(city: str, lat: float, lon: float) -> dict:
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            data = await response.json()
            temp = data["current_weather"]["temperature"]
            return {"city": city, "temperature": temp}

async def main() -> None:
    results = await asyncio.gather(
        fetch_temperature("New York", 40.71, -74.01),
        fetch_temperature("London", 51.51, -0.13),
        fetch_temperature("Tokyo", 35.68, 139.69),
    )
    for result in results:
        print(f"{result['city']}: {result['temperature']}°C")

asyncio.run(main())