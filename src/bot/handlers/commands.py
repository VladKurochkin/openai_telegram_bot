from telegram import Update
from src.bot.keyboards import (get_random_fact_keyboard, get_quiz_topic_keyboard,
                               get_quiz_options_keyboard, get_finish_keyboard)
from telegram.ext import ContextTypes
from src.bot.interfaces import start, translator_interface, quiz_interface
from src.bot.load_resources import load_messages, load_prompt, load_image
from src.bot.send_messages import send_image_with_caption
from src.bot.utils.decorators import safe_handler
from src.services.openai_client import ask_gpt


async def handle_finish_callback(update: Update, context: ContextTypes):
    context.user_data.clear()
    await start(update, context)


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


async def handle_talk_callback(update: Update, context: ContextTypes, personality: str):
    context.user_data['mode'] = f"talk_{personality}"
    image_path = load_image(f"talk_{personality}")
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
            await quiz_interface(update, context)
        else:
            topic = data.split("_", 1)[1]
            await handle_quiz_callback(update, context, topic)

    elif data.startswith("translate_"):
        lang_code = data.split("_")[1]
        context.user_data['mode'] = f"translator_{lang_code}"
        await update.callback_query.edit_message_text("Введіть текст для перекладу:")

    elif data == "more_word":
        text = load_messages("training")
        gpt_response = await ask_gpt("", text, context_label="training_more")

        if "-" in gpt_response:
            word, translation = map(str.strip, gpt_response.split("-", 1))
            context.user_data['training'] = {'word': word, 'translation': translation}
            await query.message.reply_text(
                f"🧠 Слово: *{word}*\n\nНапишіть переклад цього слова українською:",
                parse_mode='Markdown'
            )
        else:
            await query.message.reply_text("Не вдалося отримати нове слово. Спробуйте ще раз.")











