import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.environ.get("8919191853:AAEmhY3dlkqrJbLFn_tApSe0jGMq9BO5Sqg")
WEB_APP_URL = "https://dewstribe.vercel.app/"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

def get_link_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(
            text="🌐 Open DewsTribe Website",
            web_app=WebAppInfo(url=WEB_APP_URL)
        )]
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🔥 *Welcome to DewsTribe Bot!*\n\n"
        "We are *De Indelible Worshippers* — Wired to Worship.\n"
        "Raising a generation marked by His presence. A global Christian worship movement "
        "focused on encounter, prayer, and the Word.\n\n"
        "You can chat with me anytime! Ask me about:\n"
        "• Who we are\n"
        "• Our vision / mission\n"
        "• Upcoming events / worship\n"
        "• How to join the community\n\n"
        "Or tap the button below to open our app 👇"
    )
    await update.message.reply_text(
        text,
        reply_markup=get_link_keyboard(),
        parse_mode="Markdown"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text.lower().strip()

    if any(word in user_text for word in ["hi", "hello", "hey", "good morning", "good evening"]):
        reply = (
            "Hello! 👋 Welcome to *De Indelible Worshippers (DewsTribe)*.\n"
            "How can I help you today? You can ask about our ministry, vision, or events."
        )
        await update.message.reply_text(reply, parse_mode="Markdown", reply_markup=get_link_keyboard())

    elif any(word in user_text for word in ["who", "about", "ministry", "dewstribe", "dews"]):
        reply = (
            "🙌 *About De Indelible Worshippers (DewsTribe)*\n\n"
            "De Indelible Worshippers is a global Christian worship movement focused on "
            "encounter, prayer, and the Word. We are raising a generation marked by His presence — "
            "*Wired to Worship*.\n\n"
            "🌐 Website: https://dewstribe.vercel.app/"
        )
        await update.message.reply_text(reply, parse_mode="Markdown", reply_markup=get_link_keyboard())

    elif any(word in user_text for word in ["vision", "mission", "purpose", "goal"]):
        reply = (
            "🎯 *Our Vision & Mission*\n\n"
            "We exist to raise a generation marked by God's presence, committed to worship, "
            "prayer, and the Word. Our focus is spiritual encounter and transformation."
        )
        await update.message.reply_text(reply, parse_mode="Markdown")

    elif any(word in user_text for word in ["join", "community", "group", "fellowship"]):
        reply = (
            "🤝 *Join the Dewstribe Community*\n\n"
            "We would love to have you! Visit our website below to connect with the community "
            "and stay updated on gatherings."
        )
        await update.message.reply_text(reply, parse_mode="Markdown", reply_markup=get_link_keyboard())

    elif any(word in user_text for word in ["event", "service", "worship", "program", "meeting"]):
        reply = (
            "📅 *Worship & Events*\n\n"
            "For current and upcoming worship gatherings, check our website:\n"
            "https://dewstribe.vercel.app/"
        )
        await update.message.reply_text(reply, parse_mode="Markdown", reply_markup=get_link_keyboard())

    elif any(word in user_text for word in ["link", "website", "app", "site"]):
        reply = "Here is our official website 👇"
        await update.message.reply_text(reply, reply_markup=get_link_keyboard())

    else:
        reply = (
            "Thanks for your message! 🙏\n\n"
            "I can tell you about *De Indelible Worshippers (DewsTribe)*, our vision, "
            "events, and how to join. Try asking:\n"
            "• \"Who are you?\"\n"
            "• \"What is your vision?\"\n"
            "• \"How do I join?\"\n"
            "• \"Show events\"\n\n"
            "Or tap below to open our website 👇"
        )
        await update.message.reply_text(reply, parse_mode="Markdown", reply_markup=get_link_keyboard())

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
