from pyrogram import Client, filters
from pyrogram.types import Message
from utils.helpers import sc

HELP = (
    sc("Info Bot — Commands") + "\n"
    + sc("─" * 28) + "\n"
    + sc("/num <phone>  — number osint lookup") + "\n"
    + sc("/help         — show this menu") + "\n"
    + sc("─" * 28) + "\n"
    + sc("Powered by SayaProject")
)

@Client.on_message(filters.command("start"))
async def start(_, msg: Message):
    await msg.reply(
        sc("Welcome to Info Bot") + "\n\n" + HELP
    )

@Client.on_message(filters.command("help"))
async def help_cmd(_, msg: Message):
    await msg.reply(HELP)
