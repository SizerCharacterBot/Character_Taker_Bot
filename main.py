import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Get your bot token securely from environment variables (Render)
BOT_TOKEN = os.getenv("BOT_TOKEN")

# --- Simple Start Command ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Hello! Your bot is working perfectly!")

# --- Harem Command Example ---
async def harem(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("💖 Your harem is currently empty! Capture some characters first!")

# --- Create Bot Application ---
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Commands
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("harem", harem))

    print("✅ Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()