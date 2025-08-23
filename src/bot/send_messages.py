from telegram import BotCommand, MenuButtonCommands, BotCommandScopeChat, Update
from telegram.ext import ContextTypes
import logging


async def show_menu(update: Update, context: ContextTypes.DEFAULT_TYPE, commands: dict):
    command_list = [BotCommand(key, value) for key, value in commands.items()]
    await context.bot.set_my_commands(
        command_list,
        scope=BotCommandScopeChat(chat_id=update.effective_chat.id)
    )
    await context.bot.set_chat_menu_button(
        menu_button=MenuButtonCommands(),
        chat_id=update.effective_chat.id
    )


async def send_image_with_caption(update, image_path: str, caption: str, reply_markup=None):
    message = (
        getattr(update, 'message', None)
        or getattr(update, 'callback_query', None) and update.callback_query.message
    )
    if message is None:
        logging.error("Не вдалося отримати message для reply_photo")
        return
    with open(image_path, 'rb') as photo:
        await message.reply_photo(
            photo=photo,
            caption=caption,
            reply_markup=reply_markup
        )