import asyncio
import os
import random
from aiogram import Bot, Dispatcher, Router
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command

from config import TOKEN


bot = Bot(token=TOKEN)
dp = Dispatcher()
router = Router()
dp.include_router(router)

NOTES_FILE = "notes.txt"


# ---------- Фразы ----------
ADD_PHRASES = [
    "📝 Готово! Я запомнил 😉",
    "✨ Добавил, движемся дальше",
    "💛 Сохранил, это важно",
    "😌 Есть! Одной мыслью меньше"
]

EMPTY_PHRASES = [
    "🌱 Пока тут пусто — можно выдохнуть",
    "🕊️ Ничего нет, чистый лист",
    "✨ Свобода! Заметок пока нет"
]

START_PHRASES = [
    "💑 Привет! Я ваш общий помощник.\nВсё, что вы здесь пишете — важно для вас двоих ❤️",
    "👋 Я здесь, чтобы помогать вам в рутине и заботе друг о друге 💛",
    "✨ Это ваше пространство для мыслей, дел и мелочей"
]


# ---------- Работа с файлом ----------
def load_notes():
    if not os.path.exists(NOTES_FILE):
        return []
    with open(NOTES_FILE, "r", encoding="utf-8") as f:
        return f.read().splitlines()


def save_notes(notes):
    with open(NOTES_FILE, "w", encoding="utf-8") as f:
        for note in notes:
            f.write(note + "\n")


# ---------- Кнопки ----------
keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="➕ Добавить заметку")],
        [KeyboardButton(text="📋 Наши заметки")],
        [KeyboardButton(text="❌ Очистить всё")]
    ],
    resize_keyboard=True
)


# ---------- /start ----------
@router.message(Command("start"))
async def start_handler(message: Message):
    await message.answer(
        random.choice(START_PHRASES),
        reply_markup=keyboard
    )


# ---------- Сообщения ----------
@router.message()
async def handler(message: Message):
    text = message.text
    notes = load_notes()

    # добавить кнопку
    if text == "➕ Добавить заметку":
        await message.answer("✏️ Напиши то, что важно запомнить")

    # показать заметки
    elif text == "📋 Наши заметки":
        if not notes:
            await message.answer(random.choice(EMPTY_PHRASES))
        else:
            result = "📋 Наши заметки:\n━━━━━━━━━━━━━━\n"
            for i, note in enumerate(notes, 1):
                result += f"{i}. {note}\n"
            await message.answer(result)

    # очистить всё
    elif text == "❌ Очистить всё":
        save_notes([])
        await message.answer("🧹 Готово. Начинаем с чистого листа ✨")

    # любой другой текст → считаем заметкой
    else:
        notes.append(text)
        save_notes(notes)
        await message.answer(random.choice(ADD_PHRASES))


# ---------- Запуск ----------
async def main():
    print("🤖 Бот запущен")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

