from telegram import Update
from src.bot.keyboards import (get_random_fact_keyboard, get_talk_keyboard, get_quiz_topic_keyboard,
                               get_translation_language_keyboard)
from telegram.ext import ContextTypes
from src.bot.load_resources import load_messages, load_prompt, load_image, load_menu
from src.bot.send_messages import show_menu, send_image_with_caption
from src.bot.utils.decorators import safe_handler
from src.services.openai_client import ask_gpt


async def start(update: Update, context: ContextTypes):
    text = load_messages("main")
    image_path = load_image("main")
    menu_commands = load_menu("main")
    await send_image_with_caption(update, image_path, text)
    await show_menu(update, context, menu_commands)

@safe_handler
async def random_interface(update: Update, context: ContextTypes):
    text = load_messages("random")
    prompt = load_prompt("random")
    image_path = load_image("random")
    reply_markup = get_random_fact_keyboard()
    gpt_response = await ask_gpt("", prompt, context_label="random_fact")
    await send_image_with_caption(update, image_path, caption=f"{text}\n\n{gpt_response}", reply_markup=reply_markup)

async def gpt_interface(update: Update, context: ContextTypes):
    text = load_messages("gpt")
    image_path = load_image("gpt")
    context.user_data['mode'] = 'gpt'
    await send_image_with_caption(update, image_path, text)

async def talk_interface(update: Update, context: ContextTypes):
    text = load_messages("talk")
    image_path = load_image("talk")
    reply_markup = get_talk_keyboard()
    await send_image_with_caption(update, image_path, text, reply_markup=reply_markup)

async def quiz_interface(update: Update, context: ContextTypes):
    text = load_messages("quiz")
    image_path = load_image("quiz")
    reply_markup = get_quiz_topic_keyboard()
    await send_image_with_caption(update, image_path, text, reply_markup=reply_markup)

async def translator_interface(update: Update, context: ContextTypes):
    context.user_data['mode'] = 'translator_select'
    await update.message.reply_text("Оберіть мову перекладу:", reply_markup=get_translation_language_keyboard())

@safe_handler
async def training_interface(update: Update, context: ContextTypes):
    context.user_data['mode'] = 'training'
    text = load_messages("training")
    gpt_response = await ask_gpt("", text, context_label="training_start")

    if "-" in gpt_response:
        word, translation = map(str.strip, gpt_response.split("-", 1))
        context.user_data['training'] = {'word': word, 'translation': translation}
        await update.message.reply_text(f"🧠 Слово: *{word}*\n\nНапишіть переклад цього слова українською:",
                                        parse_mode='Markdown')
    else:
        await update.message.reply_text("Не вдалося отримати слово. Спробуйте ще раз.")