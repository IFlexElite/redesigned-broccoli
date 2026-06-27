import json
import re
import aiohttp
from pyrogram import Client, filters
from pyrogram.types import Message
from utils.helpers import sc

OSINT_URL = "https://rootx-osint.in/"
OSINT_KEY  = "RootXIndia"


@Client.on_message(filters.command("num"))
async def num_lookup(_, msg: Message):
    args = msg.text.split(None, 1)
    if len(args) < 2:
        return await msg.reply(
            sc("Usage  : /num <phone>") + "\n"
            + sc("Example: /num +919876543210")
        )

    query  = args[1].strip()
    status = await msg.reply(sc("Looking up..."))

    params = {"type": "num", "key": OSINT_KEY, "query": query}
    try:
        async with aiohttp.ClientSession() as s:
            async with s.get(
                OSINT_URL, params=params,
                timeout=aiohttp.ClientTimeout(total=15)
            ) as r:
                ct  = r.headers.get("Content-Type", "")
                raw = await r.text()

        if "application/json" in ct or raw.lstrip().startswith("{"):
            data = json.loads(raw)
            text = _fmt(query, data)
        else:
            clean = re.sub(r"<[^>]+>", "", raw).strip()
            text  = sc(f"Number : {query}") + "\n\n" + clean[:3000]

    except aiohttp.ClientConnectorError:
        text = sc("Error: could not reach OSINT API")
    except Exception as e:
        text = sc(f"Error: {e}")

    await status.edit(text)


def _fmt(query: str, data: dict) -> str:
    lines = [sc(f"Number Lookup : {query}"), sc("─" * 32)]

    def _add(d: dict, indent: int = 0):
        pad = "  " * indent
        for k, v in d.items():
            key = sc(str(k).replace("_", " ").title())
            if isinstance(v, dict):
                lines.append(f"{pad}{key}")
                _add(v, indent + 1)
            elif isinstance(v, list):
                val = ", ".join(str(i) for i in v) if v else sc("none")
                lines.append(f"{pad}{key} : {val}")
            elif v not in (None, "", "null", "N/A", "n/a"):
                lines.append(f"{pad}{key} : {v}")

    if isinstance(data, dict):
        _add(data)
    else:
        lines.append(str(data))

    lines.append(sc("─" * 32))
    return "\n".join(lines)
