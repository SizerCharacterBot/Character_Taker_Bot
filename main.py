import random
import json
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# --- Game Data ---
characters = [
    {"name": "Naruto", "anime": "Naruto"},
    {"name": "Luffy", "anime": "One Piece"},
    {"name": "Goku", "anime": "Dragon Ball"},
    {"name": "Tanjiro", "anime": "Demon Slayer"},
    {"name": "Saitama", "anime": "One Punch Man"},
    {"name": "Eren", "anime": "Attack on Titan"},
    {"name": "Gojo", "anime": "Jujutsu Kaisen"},
    {"name": "Light", "anime": "Death Note"},
]

active_character = None
player_data = {}

# --- Save Data ---
def save_data():
    with open("players.json", "w") as f:
        json.dump(player_data, f)

def load_data():
    global player_data
    try:
        with open("players.json", "r") as f:
            player_data = json.load(f)
    except:
        player_data = {}

# --- Commands ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome to Anime Capture Game 🎮! Type /spawn to begin!")

async def spawn(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global active_character
    active_character = random.choice(characters)
    await update.message.reply_text(f"A wild anime character has appeared! 👀\nGuess their name!")

async def guess(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global active_character
    if not active_character:
        return
    name = update.message.text.strip().lower()
    if name == active_character["name"].lower():
        user = update.message.from_user
        player_id = str(user.id)
        if player_id not in player_data:
            player_data[player_id] = {"name": user.first_name, "characters": []}
        player_data[player_id]["characters"].append(active_character["name"])
        save_data()
        await update.message.reply_text(f"🎉 {user.first_name} captured {active_character['name']} from {active_character['anime']}!")
        active_character = None
    else:
        await update.message.reply_text("❌ Wrong guess! Try again.")

async def mychars(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    player_id = str(user.id)
    if player_id not in player_data or not player_data[player_id]["characters"]:
        await update.message.reply_text("You haven’t captured any characters yet 😢")
    else:
        chars = ", ".join(player_data[player_id]["characters"])
        await update.message.reply_text(f"🧩 Your characters: {chars}")

async def leaderboard(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not player_data:
        await update.message.reply_text("No one has captured any characters yet 😅")
        return
    scores = sorted(player_data.items(), key=lambda x: len(x[1]["characters"]), reverse=True)
    text = "🏆 Leaderboard 🏆\n"
    for i, (pid, pdata) in enumerate(scores[:10], start=1):
        text += f"{i}. {pdata['name']} — {len(pdata['characters'])} captures\n"
    await update.message.reply_text(text)

# --- Run Bot ---
load_data()
BOT_TOKEN = "8228940597:AAGLTrQp9Xj77zgiuVVhHGHr_sPe0Jm-jXc"

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("spawn", spawn))
app.add_handler(CommandHandler("harem", mychars))
app.add_handler(CommandHandler("gtop", leaderboard))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, guess))

print("✅ Bot is running...")
app.run_polling()