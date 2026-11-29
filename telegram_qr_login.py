import asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
import qrcode

async def main():
    api_id = int(input("API_ID: ").strip())
    api_hash = input("API_HASH: ").strip()

    async with TelegramClient(StringSession(), api_id, api_hash) as client:
        qr_login = await client.qr_login()
        qr = qrcode.QRCode(border=1)
        qr.add_data(qr_login.url)
        qr.make(fit=True)
        print("\\nScan this QR from Telegram > Settings > Devices > Link Desktop Device:\\n")
        qr.print_ascii(invert=True)
        print("\\nWaiting for QR scan...")
        try:
            await qr_login.wait()
        except Exception as exc:
            print("QR login failed or expired:", exc)
            return

        print("\\nLOGIN SUCCESSFUL.")
        print("Copy this session string to FadeHost environment variable TELETHON_SESSION.")
        print("Keep it secret. Anyone with it may access your Telegram account.")
        print("\\n" + client.session.save())

if __name__ == "__main__":
    asyncio.run(main())
