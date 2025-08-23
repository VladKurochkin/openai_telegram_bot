from config import path_to_messages, path_to_images, path_to_prompts
from telegram import BotCommand, MenuButtonCommands, BotCommandScopeChat, Update
from telegram.ext import ContextTypes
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

def load_messages(name: str) -> str:
    with open(path_to_messages / f"{name}.txt", encoding="utf-8") as file:
        return file.read()

def load_prompt(name: str) -> str:
    with open(path_to_prompts / f"{name}.txt", encoding="utf-8") as file:
        return file.read()

def get_image_path(name: str) -> str:
    return str(path_to_images / f"{name}.jpg")

async def show_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE,
                         commands: dict):
    command_list = [BotCommand(key, value) for key, value in commands.items()]
    await context.bot.set_my_commands(command_list, scope=BotCommandScopeChat(
        chat_id=update.effective_chat.id))
    await context.bot.set_chat_menu_button(menu_button=MenuButtonCommands(),
                                           chat_id=update.effective_chat.id)

async def send_image_with_caption(update, image_path: str, caption: str, reply_markup=None):
    message = (
        getattr(update, 'message', None)
        or getattr(update, 'callback_query', None) and update.callback_query.message
    )
    if message is None:
        logging.error("Не вдалося отримати message для reply_photo")
        return
    with open(image_path, 'rb') as photo:
        await message.reply_photo(photo=photo, caption=caption, reply_markup=reply_markup)


