"""Generate a Telethon StringSession for SERADJ STORE SIM balance monitoring.

Run locally or in Termux, never in a public group. Keep the printed session secret.
Install first: python -m pip install telethon
"""
import asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession

async def main():
    print("Get API_ID and API_HASH from https://my.telegram.org")
    api_id = int(input("API_ID: ").strip())
    api_hash = input("API_HASH: ").strip()
    phone = input("Phone number with country code (e.g. +213...): ").strip()
    client = TelegramClient(StringSession(), api_id, api_hash)
    await client.start(phone=phone)
    session = client.session.save()
    print("\nTELETHON_SESSION (keep private; do not send it to anyone):\n")
    print(session)
    await client.disconnect()

if __name__ == "__main__":
    asyncio.run(main())
