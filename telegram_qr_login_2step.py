import asyncio
from getpass import getpass
from telethon import TelegramClient
from telethon.sessions import StringSession
from telethon.errors import SessionPasswordNeededError
import qrcode

async def main():
    api_id = int(input("API_ID: ").strip())
    api_hash = input("API_HASH: ").strip()
    client = TelegramClient(StringSession(), api_id, api_hash)
    await client.connect()
    try:
        if not await client.is_user_authorized():
            qr_login = await client.qr_login()
            qr = qrcode.QRCode(border=1)
            qr.add_data(qr_login.url)
            qr.make(fit=True)
            print("\\nScan this QR in Telegram > Settings > Devices > Link Desktop Device:\\n")
            qr.print_ascii(invert=True)
            print("\\nWaiting for QR scan...")
            try:
                await qr_login.wait()
            except SessionPasswordNeededError:
                print("\\nTwo-step verification is enabled.")
                password = getpass("Enter your Telegram two-step verification password: ")
                await client.sign_in(password=password)
        print("\\nLOGIN SUCCESSFUL.")
        print("Copy the session string to FadeHost as TELETHON_SESSION.")
        print("Keep it secret. Anyone with it may access your Telegram account.")
        print("\\n" + client.session.save())
    finally:
        await client.disconnect()

if __name__ == "__main__":
    asyncio.run(main())
