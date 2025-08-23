# 🧠 Telegram GPT Assistant Bot

A modular, multilingual Telegram bot powered by OpenAI GPT. Supports chat, random facts, quizzes, translation and vocabulary training.

## 🚀 Features

- /start - Welcome message with main menu
- 🤖 Random fact generator with GPT integration
- ❓ Quiz mode with dynamic questions and answer validation
- 🌐 Translator with language selection and GPT-powered translations
- 📚 Vocabulary trainer with spaced repetition logic
- 🧠 Personality-based conversations (Cobain, Hawking, Nietzsche, Queen, Tolkien)

## 🛠️ Requirements

- Python 3.10+
- Telegram Bot Token (from @BotFather)
- OpenAI API Key

## 📦 Installation

Install dependencies:

1. pip install -r requirements.txt
2. pip install python-dotenv
3. 1) Copy the sample file:
    cp .env.sample .env
   2) Open .env and fill in your credentials:
   OPENAI_API_KEY=<your_openai_token>
   TG_BOT_API_KEY=<your_telegram_token>

## Run the bot:

python src/main.py


