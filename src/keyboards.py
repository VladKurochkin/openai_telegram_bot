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
        [InlineKeyboardButton("Фредді Мерк'юрі", callback_data='talk_queen')],
        [InlineKeyboardButton("Дж.Р.Р. Толкін", callback_data='talk_tolkien')]
    ])

def get_quiz_topic_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Історія", callback_data='quiz_history')],
        [InlineKeyboardButton("Наука", callback_data='quiz_science')],
        [InlineKeyboardButton("Мистецтво", callback_data='quiz_art')],
        [InlineKeyboardButton("Спорт", callback_data='quiz_sport')]
    ])

def get_quiz_answer_keyboard(topic):
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Ще питання", callback_data=f'quiz_{topic}')],
        [InlineKeyboardButton("Змінити тему", callback_data='quiz_change_topic')],
        [InlineKeyboardButton("Закінчити", callback_data='finish')]
    ])

def get_finish_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Закінчити", callback_data='finish')]
    ])
