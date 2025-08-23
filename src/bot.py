from config import TG_BOT_API_KEY
from commands import start, random_fact, gpt_interface, talk_with_personality, quiz_game, handle_text_messages, handle_callback, translator_interface
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, filters

app = ApplicationBuilder().token(TG_BOT_API_KEY).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("random", random_fact))
app.add_handler(CommandHandler("gpt", gpt_interface))
app.add_handler(CommandHandler("talk", talk_with_personality))
app.add_handler(CommandHandler("quiz", quiz_game))
app.add_handler(CommandHandler("translator", translator_interface))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text_messages))
app.add_handler(CallbackQueryHandler(handle_callback))

app.run_polling()