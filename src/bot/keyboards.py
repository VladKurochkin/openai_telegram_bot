from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def get_random_fact_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Хочу ще факт", callback_data='random_again')],
        [InlineKeyboardButton("Закінчити", callback_data='finish')]
    ])

def get_talk_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Курт Кобейн", callback_data='talk_cobain')],
        [InlineKeyboardButton("Стівен Хокінг", callback_data='talk_hawking')],
        [InlineKeyboardButton("Фрідріх Ніцше", callback_data='talk_nietzsche')],
        [InlineKeyboardButton("Єлизавета II", callback_data='talk_queen')],
        [InlineKeyboardButton("Дж.Р.Р. Толкін", callback_data='talk_tolkien')]
    ])

def get_quiz_topic_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Python", callback_data='quiz_prog')],
        [InlineKeyboardButton("Математичні теорії", callback_data='quiz_math')],
        [InlineKeyboardButton("Біологія", callback_data='quiz_biology')],
        [InlineKeyboardButton("Закінчити", callback_data='finish')]
    ])

def get_quiz_options_keyboard(topic: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("A", callback_data=f"quiz_answer_{topic}_A")],
        [InlineKeyboardButton("B", callback_data=f"quiz_answer_{topic}_B")],
        [InlineKeyboardButton("C", callback_data=f"quiz_answer_{topic}_C")],
        [InlineKeyboardButton("D", callback_data=f"quiz_answer_{topic}_D")],
        [InlineKeyboardButton("Змінити тему", callback_data="quiz_change_topic")]
    ])

def get_translation_language_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Англійська", callback_data="translate_en")],
        [InlineKeyboardButton("Німецька", callback_data="translate_de")],
        [InlineKeyboardButton("Французька", callback_data="translate_fr")],
        [InlineKeyboardButton("Завершити", callback_data="finish")]
    ])

def get_training_keyboard():
    keyboard = [
        [InlineKeyboardButton("🔁 Ще слово", callback_data="more_word")]
    ]
    return InlineKeyboardMarkup(keyboard)

def get_finish_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Закінчити", callback_data='finish')]
    ])
