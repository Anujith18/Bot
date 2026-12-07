
import logging
from pyrogram import Client, filters
from pyrogram.enums import MessageEntityType

logging.basicConfig(level=logging.INFO)

API_ID = 123456
API_HASH = "YOUR_API_HASH"
BOT_TOKEN = "YOUR_BOT_TOKEN"

app = Client(
    "Emoji_ID_Bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)


@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_text(
        "👋 Welcome!\n\n"
        "Send an Animated Emoji to this bot.\n"
        "Then reply to that emoji with /getemoji\n\n"
        "I will return its Custom Emoji ID."
    )


@app.on_message(filters.command("getemoji"))
async def getemoji(client, message):

    if not message.reply_to_message:
        return await message.reply_text(
            "⚠️ Reply to an Animated Emoji with /getemoji"
        )

    replied = message.reply_to_message

    entities = replied.entities or []
    entities += replied.caption_entities or []

    for entity in entities:
        if entity.type == MessageEntityType.CUSTOM_EMOJI:
            emoji_id = entity.custom_emoji_id

            return await message.reply_text(
                f"✅ Animated Emoji ID Found!\n\n"
                f"`{emoji_id}`\n\n"
                f"HTML Format:\n"
                f'`<tg-emoji emoji-id="{emoji_id}">😀</tg-emoji>`'
            )

    await message.reply_text(
        "❌ Custom Emoji ID not found.\n"
        "Please send an actual Telegram Custom Emoji."
    )


app.run()
