import logging

def safe_handler(func):
    async def wrapper(*args, **kwargs):
        try:
            await func(*args, **kwargs)
        except Exception as e:
            logging.error(f"Помилка: {e}")
            import traceback
            logging.error(traceback.format_exc())
            update = args[0] if args else None
            if update and hasattr(update, "message"):
                await update.message.reply_text("Виникла помилка. Спробуйте ще раз.")
    return wrapper