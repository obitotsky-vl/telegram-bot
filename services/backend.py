import aiohttp
from config import cfg

async def get_services() -> list[dict]:
    async with aiohttp.ClientSession() as session:
        async with session.get(f"{cfg.backend_api_url}/services") as resp:
            resp.raise_for_status()
            return await resp.json()

async def get_user(telegram_id: str) -> dict:
    async with aiohttp.ClientSession() as session:
        async with session.get(f"{cfg.backend_api_url}/users?telegram_id={telegram_id}") as resp:
            resp.raise_for_status()
            return await resp.json()

async def create_booking(slot_id: str, user_id: str, metadata: dict) -> dict:
    payload = {
        "slot_id": slot_id,
        "user_id": user_id,
        "metadata": metadata
    }
    async with aiohttp.ClientSession() as session:
        async with session.post(f"{cfg.backend_api_url}/booking", json=payload) as resp:
            resp.raise_for_status()
            return await resp.json()

async def get_slots(branch_id: str) -> list[dict]:
    async with aiohttp.ClientSession() as session:
        async with session.get(f"{cfg.backend_api_url}/slots?branch_id={branch_id}") as resp:
            resp.raise_for_status()
            return await resp.json()

async def send_notification(recipient_id: str, message: str) -> dict:
    payload = {
        "recipient_id": recipient_id,
        "message": message
    }
    async with aiohttp.ClientSession() as session:
        async with session.post(cfg.notifier_api_url, json=payload) as resp:
            resp.raise_for_status()
            return await resp.json()