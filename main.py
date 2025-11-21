# Telegram Auto Poster Bot with Auto-Detect Channels (FINAL FIXED VERSION)
# Install: pip install python-telegram-bot==20.7

from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, ChatMemberHandler, CallbackContext
import asyncio
import os

BOT_TOKEN = "8424413475:AAGphyDSCNq91_lgHEmgIA6ZjwFHzyoKzmY"

IMAGE_URL = "https://t.me/CodestroBotPics/5"

POST_TEXT = """
<b>➡️ Making Big Viral Telegram Bots 🚀</b>

<b>— 100% Free To Add Channel !</b>
<b>— Daily 400-500+ Members Come !!</b>

<b>⭐️ Send Channel Link -> @Codestro    ✅</b>

<b>Note :- Only 100+ Members Channel Allowed</b>
"""

POST_INTERVAL = 180
DELETE_BEFORE_NEXT = 170

BUTTON = InlineKeyboardMarkup(
    [[InlineKeyboardButton(text="Message - @Codestro", url="https://t.me/Codestro")]]
)

CHANNEL_FILE = "channels.txt"
last_message_ids = {}

bot = Bot(token=BOT_TOKEN)


# ------------------------------------------
# LOAD CHANNELS
# ------------------------------------------
def load_channels():
    if not os.path.exists(CHANNEL_FILE):
        return []
    with open(CHANNEL_FILE, "r") as f:
        return [line.strip() for line in f.readlines() if line.strip()]


# ------------------------------------------
# SAVE NEW CHANNEL ID
# ------------------------------------------
def save_channel(chat_id: str):
    channels = load_channels()
    if chat_id not in channels:
        with open(CHANNEL_FILE, "a") as f:
            f.write(chat_id + "\n")
        print(f"📌 Auto-saved channel: {chat_id}")


# ------------------------------------------
# AUTO-DETECT WHEN BOT IS ADDED AS ADMIN
# ------------------------------------------
async def chat_member_update(update: Update, context: CallbackContext):
    new = update.my_chat_member.new_chat_member
    chat = update.effective_chat

    if chat.type == "channel" and new.status == "administrator":
        save_channel(str(chat.id))
        print(f"🚀 Bot added as admin in: {chat.title} ({chat.id})")


# ------------------------------------------
# AUTO POSTING LOOP
# ------------------------------------------
async def auto_poster():
    await asyncio.sleep(3)  # wait for bot to start

    while True:
        channels = load_channels()

        for channel_id in channels:

            # DELETE OLD
            if channel_id in last_message_ids:
                try:
                    await bot.delete_message(channel_id, last_message_ids[channel_id])
                    print(f"Deleted old post in {channel_id}")
                except:
                    pass

            # SEND NEW POST
            try:
                sent = await bot.send_photo(
                    chat_id=channel_id,
                    photo=IMAGE_URL,
                    caption=POST_TEXT,
                    parse_mode="HTML",
                    reply_markup=BUTTON
                )
                last_message_ids[channel_id] = sent.message_id
                print(f"Posted in {channel_id}")

            except Exception as e:
                print(f"❌ Posting error in {channel_id}: {e}")

        await asyncio.sleep(POST_INTERVAL)


# ------------------------------------------
# MAIN (NO ASYNCIO.RUN)
# ------------------------------------------
def main():
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(ChatMemberHandler(chat_member_update, ChatMemberHandler.MY_CHAT_MEMBER))

    # Start auto poster inside the application's event loop
    application.job_queue.run_once(lambda ctx: asyncio.create_task(auto_poster()), when=1)

    print("🔥 Bot started with auto-detect channel system")
    application.run_polling()


if __name__ == "__main__":
    main()
