import asyncio
import logging
from aiohttp import web
from pyrogram import Client
from config import API_ID, API_HASH, BOT_TOKEN, PORT

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
log = logging.getLogger(__name__)

# ── health server ────────────────────────────────────────────────
async def _health(_):
    return web.Response(text="OK")

async def start_health():
    app = web.Application()
    app.router.add_get("/", _health)
    app.router.add_get("/health", _health)
    runner = web.AppRunner(app)
    await runner.setup()
    await web.TCPSite(runner, "0.0.0.0", PORT).start()
    log.info(f"Health server on port {PORT}")

# ── bot ─────────────────────────────────────────────────────────
bot = Client(
    "InfoBot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    plugins=dict(root="plugins"),
)

async def main():
    await start_health()
    async with bot:
        log.info("Bot started")
        await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
