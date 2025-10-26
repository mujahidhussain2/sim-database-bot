from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import aiohttp, os, json

TOKEN = os.getenv("7913354388:AAGqTMgRE_nkYTd9-HQanPGOsjPB6Co8HRY")

# channels jinke join hone zaroori hain
REQUIRED_CHANNELS = ["@MHCryptoZone", "@mujahideditx2"]

async def is_user_member(app, user_id):
    """Check if user is member of all required channels"""
    for ch in REQUIRED_CHANNELS:
        try:
            member = await app.get_chat_member(ch, user_id)
            if member.status not in ("member", "administrator", "creator"):
                return False
        except Exception:
            return False
    return True


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "👋 *Mujahid Editx Sim Database Bot*\n\n"
        "👉 Is bot ka use karne ke liye pehle in channels ko join karo:\n"
        "1️⃣ [MHCryptoZone](https://t.me/MHCryptoZone)\n"
        "2️⃣ [Mujahid Editx 2](https://t.me/mujahideditx2)\n\n"
        "Phir `/start` likh kar dubara bhejo ✅"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def fetch_data(number):
    api_url = f"https://fam-official.serv00.net/api/database.php?number={number}"
    proxy_url = f"https://api.allorigins.win/get?url={api_url}"
    async with aiohttp.ClientSession() as session:
        async with session.get(proxy_url) as resp:
            data = await resp.json()
            contents = json.loads(data["contents"])
            return contents

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    if not await is_user_member(context.application, user_id):
        await update.message.reply_text(
            "⚠️ Pehle in channels ko join karo:\n"
            "➡️ https://t.me/MHCryptoZone\n"
            "➡️ https://t.me/mujahideditx2\n\nPhir dobara try karo ✅"
        )
        return

    number = update.message.text.strip()
    if not number.isdigit():
        await update.message.reply_text("⚠️ Valid phone number bhejo.")
        return
    await update.message.reply_text("⏳ Fetching details...")

    try:
        result = await fetch_data(number)
        if result.get("success") and result.get("data"):
            user = result["data"][0]
            msg = (
                f"📱 Number: {user.get('number','Not found')}\n"
                f"❤️ Name: {user.get('name','Not found')}\n"
                f"🪪 CNIC: {user.get('cnic','Not found')}\n"
                f"📍 Address: {user.get('address','Not found')}"
            )
        else:
            msg = "⚠️ Data Not Found."
    except Exception as e:
        msg = f"❌ Error fetching data: {e}"
    await update.message.reply_text(msg)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

if __name__ == "__main__":
    app.run_polling()