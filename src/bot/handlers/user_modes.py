from telegram import Update
from src.bot.keyboards import get_finish_keyboard, get_translation_language_keyboard, get_training_keyboard
from telegram.ext import ContextTypes
from src.bot.load_resources import load_prompt
from src.bot.utils.decorators import safe_handler
from src.services.openai_client import ask_gpt
from src.bot.handlers.commands import handle_quiz_answer


@safe_handler
async def handle_gpt_mode(update: Update, context: ContextTypes):
    prompt = load_prompt("gpt")
    user_text = update.message.text
    gpt_response = await ask_gpt(user_text, prompt, context_label="gpt_mode")
    await update.message.reply_text(gpt_response)

@safe_handler
async def handle_talk_mode(update: Update, context: ContextTypes, personality: str):
    prompt = load_prompt(f"talk_{personality}")
    reply_markup = get_finish_keyboard()
    user_text = update.message.text
    gpt_response = await ask_gpt(user_text, prompt, context_label=f"talk_{personality}")
    await update.message.reply_text(gpt_response, reply_markup=reply_markup)


async def handle_text_messages(update: Update, context: ContextTypes):
    user_mode = context.user_data.get('mode', '')
    user_text = update.message.text

    if user_mode == 'gpt':
        await handle_gpt_mode(update, context)

    elif user_mode.startswith('talk_'):
        personality = user_mode.split('_')[1]
        await handle_talk_mode(update, context, personality)

    elif user_mode.startswith('quiz_'):
        topic = user_mode.split('_')[1]
        if 'quiz_question' in context.user_data:
            await handle_quiz_answer(update, context, topic, user_text)

    elif user_mode.startswith("translator_"):
        lang = user_mode.split("_")[1]
        user_text = update.message.text
        prompt = f"Translate to {lang}: {user_text}"
        gpt_response = await ask_gpt(prompt, "", context_label=f"translate_{lang}")
        reply_markup = get_translation_language_keyboard()
        await update.message.reply_text(f"Переклад:\n{gpt_response}", reply_markup=reply_markup)

    elif user_mode == 'training':
        training_data = context.user_data.get('training', {})
        word = training_data.get('word')
        user_answer = update.message.text.strip()

        check_prompt = f"Is translation of '{word}' = '{user_answer}'? Answer yes or no and explain briefly."
        gpt_response = await ask_gpt(check_prompt, "You are a vocabulary trainer.", context_label="training_check")

        emoji = "✅" if gpt_response.lower().startswith("yes") else "❌"
        await update.message.reply_text(f"{emoji} {gpt_response}", reply_markup=get_training_keyboard())