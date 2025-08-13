from dotenv import load_dotenv
import os

load_dotenv()  # Load environment variables from .env file

token = os.getenv("TELEGRAM_TOKEN")

from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# /start command with menu
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["📚 Resources"],
        ["❓ FAQ"],
        ["📨 Ask a Q"],
        ["📅 Timetable"],
        ["2nd year Intro"],
        ["wlcm"],
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text(
        "Welcome! 👋\nChoose an option below:",
        reply_markup=reply_markup
    )

# Handle menu buttons
async def handle_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_input = update.message.text

    if user_input == "📚 Resources":
        await update.message.reply_text("🔗 Here are your resources:\n- [PDF] Study Guide\n- [Link] Lecture Recordings")
    elif user_input == "❓ FAQ":
        await update.message.reply_text("❓ *FAQ*\n1. How to revise?\n2. When are the exams?\n3. Who is the delegate?")
    elif user_input == "📨 Ask a Q":
        await update.message.reply_text("✍️ Please type your question and I’ll forward it to the delegate.")
    elif user_input == "📅 Timetable":
        await update.message.reply_text("📅 Monday - Anatomy\n📅 Tuesday - Physiology\n...")
    elif user_input == "2nd year Intro":
        await update.message.reply_text("""an overview of the second year in our medical curriculum, a cornerstone of the pre-clinical cycle. This academic year is built around five integrated teaching units, each centered on a major physiological system and designed to foster both scientific rigor and clinical sensitivity.

Each unit spans five weeks, providing time for in-depth study of anatomy, histology, physiology, and either biophysics or biochemistry. The units are:

UEI01: Cardiovascular, pulmonary, and hematopoietic systems

UEI02: Digestive system

UEI03: Urinary system

UEI04: Endocrine and reproductive systems

UEI05: Nervous system and sense organs

In the second semester, the curriculum expands to include Immunology and Genetics, which are taught as standalone modules, each typically spanning four weeks.

To ensure early exposure to the clinical environment, nursing training is woven into the program, encouraging hands-on experience and patient engagement from the start.""")
    elif user_input == "wlcm":
        await update.message.reply_text("wlcoome to the bot! Use the menu to navigate.")
    else:
        await update.message.reply_text("⚠️ I didn't understand. Please use the menu.")    

# Build and run bot
app = ApplicationBuilder().token(os.getenv("TELEGRAM_TOKEN")).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_buttons))
app.run_polling()
