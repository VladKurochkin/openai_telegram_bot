from src.settings.config import TG_BOT_API_KEY
from src.bot.interfaces import start, random_interface, gpt_interface, talk_interface, quiz_interface, translator_interface, training_interface
from src.bot.handlers.commands import handle_callback
from src.bot.handlers.user_modes import handle_text_messages
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, filters


def main():
    app = ApplicationBuilder().token(TG_BOT_API_KEY).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("random", random_interface))
    app.add_handler(CommandHandler("gpt", gpt_interface))
    app.add_handler(CommandHandler("talk", talk_interface))
    app.add_handler(CommandHandler("quiz", quiz_interface))
    app.add_handler(CommandHandler("translator", translator_interface))
    app.add_handler(CommandHandler("training", training_interface))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text_messages))
    app.add_handler(CallbackQueryHandler(handle_callback))
    app.run_polling()

if __name__ == "__main__":
    main()