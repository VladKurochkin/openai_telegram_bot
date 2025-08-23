from telegram import Update
from keyboards import (get_random_fact_keyboard, get_talk_keyboard, get_quiz_topic_keyboard,
                       get_quiz_options_keyboard, get_finish_keyboard, get_translation_language_keyboard)
from telegram.ext import ContextTypes
from utils import load_messages, load_prompt, get_image_path, show_main_menu, send_image_with_caption, safe_handler
from openaiapi_client import OpenAiClient
import logging

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

openai_client = OpenAiClient()

async def ask_gpt(user_input: str, prompt: str, *, context_label: str = "") -> str:
    try:
        logging.info(f"GPT запит [{context_label}]: {user_input}")
        response = await openai_client.ask(user_input, prompt)
        logging.info(f"GPT відповідь [{context_label}]: {response}")
        return response
    except Exception as e:
        logging.error(f"Помилка в ask_gpt [{context_label}]: {e}")
        return "Вибачте, сталася помилка. Спробуйте пізніше."

async def start(update: Update, context: ContextTypes):
    text = load_messages("main")
    image_path = get_image_path("main")
    await send_image_with_caption(update, image_path, text)
    await show_main_menu(update, context, {
        'start': 'Головне меню',
        'random': 'Дізнатися випадковий цікавий факт 🧠',
        'gpt': 'Задати питання чату GPT 🤖',
        'talk': 'Поговорити з відомою особистістю 👤',
        'quiz': 'Взяти участь у квізі ❓',
        'translator': 'Перекладач 🌐'
    })


@safe_handler
async def random_fact(update: Update, context: ContextTypes):
    text = load_messages("random")
    prompt = load_prompt("random")
    image_path = get_image_path("random")
    reply_markup = get_random_fact_keyboard()
    gpt_response = await ask_gpt("", prompt, context_label="random_fact")
    await send_image_with_caption(update, image_path, caption=f"{text}\n\n{gpt_response}", reply_markup=reply_markup)

async def gpt_interface(update: Update, context: ContextTypes):
    text = load_messages("gpt")
    image_path = get_image_path("gpt")
    context.user_data['mode'] = 'gpt'
    await send_image_with_caption(update, image_path, text)



async def talk_with_personality(update: Update, context: ContextTypes):
    text = load_messages("talk")
    image_path = get_image_path("talk")
    reply_markup = get_talk_keyboard()
    await send_image_with_caption(update, image_path, text, reply_markup=reply_markup)


async def quiz_game(update: Update, context: ContextTypes):
    text = load_messages("quiz")
    image_path = get_image_path("quiz")
    reply_markup = get_quiz_topic_keyboard()
    await send_image_with_caption(update, image_path, text, reply_markup=reply_markup)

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

@safe_handler
async def handle_quiz_answer(update: Update, context: ContextTypes, topic: str, user_text: str):
    question = context.user_data.get('quiz_question', '')
    score = context.user_data.get('score', 0)

    check_prompt = f"Користувач обрав варіант '{user_text}' на питання: '{question}'. Скажи чи правильна відповідь (так/ні) та дай коротке пояснення."
    gpt_response = await ask_gpt(check_prompt, "Ти експерт з квізів. Перевіряй відповіді користувачів.", context_label="quiz_check")

    is_correct = gpt_response.strip().lower().startswith("так") or "правильна відповідь" in gpt_response.lower()
    emoji = "✅" if is_correct else "❌"

    if is_correct:
        score += 1
        context.user_data['score'] = score

    reply_markup = get_quiz_topic_keyboard()
    await update.callback_query.edit_message_caption(
        caption=f"{emoji} {gpt_response}\n\nВаш рахунок: {score}",
        reply_markup=reply_markup
    )

    del context.user_data['quiz_question']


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

@safe_handler
async def handle_random_again(update: Update, context: ContextTypes):
    prompt = load_prompt("random")
    gpt_response = await ask_gpt("", prompt, context_label="random_again")
    reply_markup = get_random_fact_keyboard()

    await update.callback_query.edit_message_caption(
        caption=f"{load_messages('random')}\n\n{gpt_response}",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def handle_random_again_callback(update: Update, context: ContextTypes):
    await handle_random_again(update, context)

async def handle_finish_callback(update: Update, context: ContextTypes):
    context.user_data.clear()
    await start(update, context)

async def handle_talk_callback(update: Update, context: ContextTypes, personality: str):
    context.user_data['mode'] = f"talk_{personality}"
    image_path = get_image_path(f"talk_{personality}")
    reply_markup = get_finish_keyboard()
    await send_image_with_caption(
        update,
        image_path,
        caption="Можете почати розмову! Напишіть ваше повідомлення.",
        reply_markup=reply_markup
    )

@safe_handler
async def handle_quiz_callback(update: Update, context: ContextTypes, topic: str):
    context.user_data['mode'] = f"quiz_{topic}"
    context.user_data.setdefault('score', 0)

    topic_prompts = {
        'prog': 'Створи одне цікаве питання на тему програмування мовою python з 4 варіантами відповідей. Формат: Питання? \n A) ... \n B) ... \n C) ... \n D) ...',
        'math': 'Створи одне цікаве питання з математичних теорій з 4 варіантами відповідей. Формат: Питання? \n A) ... \n B) ... \n C) ... \n D) ...',
        'biology': 'Створи одне цікаве питання з біології з 4 варіантами відповідей. Формат: Питання? \n A) ... \n B) ... \n C) ... \n D) ...',
    }

    gpt_response = await ask_gpt(topic_prompts[topic], load_prompt("quiz"), context_label=f"quiz_{topic}")
    context.user_data['quiz_question'] = gpt_response

    reply_markup = get_quiz_options_keyboard(topic)
    await update.callback_query.edit_message_caption(
        caption=f"{gpt_response}\n\nОберіть вашу відповідь:",
        reply_markup=reply_markup
    )

async def translator_interface(update: Update, context: ContextTypes):
    context.user_data['mode'] = 'translator_select'
    await update.message.reply_text("Оберіть мову перекладу:", reply_markup=get_translation_language_keyboard())

async def handle_callback(update: Update, context: ContextTypes):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == 'random_again':
        await handle_random_again_callback(update, context)
    elif data == 'finish':
        await handle_finish_callback(update, context)
    elif data == 'translator':
        await translator_interface(update, context)
    elif data.startswith('talk_'):
        personality = data.split('_')[1]
        await handle_talk_callback(update, context, personality)

    elif data.startswith("quiz_answer_"):
        _, _, topic, answer = data.split("_", 3)
        await handle_quiz_answer(update, context, topic, answer)
    elif data.startswith("quiz_"):
        if data == "quiz_change_topic":
            await quiz_game(update, context)
        else:
            topic = data.split("_", 1)[1]
            await handle_quiz_callback(update, context, topic)

    elif data.startswith("translate_"):
        lang_code = data.split("_")[1]
        context.user_data['mode'] = f"translator_{lang_code}"
        await update.callback_query.edit_message_text("Введіть текст для перекладу:")











