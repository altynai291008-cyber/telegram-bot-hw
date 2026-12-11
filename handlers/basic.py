from aiogram import Router, types, F
from aiogram.filters import Command
from datetime import datetime
import random
from database.main_db import get_all_info

router = Router()


@router.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Привет! Я твой бот.")


@router.message(F.text.lower() == "привет")
async def hello_handler(message: types.Message):
    await message.answer(f"Привет, {message.from_user.first_name}! Как твои дела?")


@router.message(Command("time"))
async def time_handler(message: types.Message):
    now = datetime.now().strftime("%H:%M:%S")
    await message.answer(f"Сейчас: {now}")


@router.message(Command("random"))
async def random_handler(message: types.Message):
    number = random.randint(1, 100)
    await message.answer(f"Твое случайное число: {number}")


@router.message(Command("list"))
async def list_handler(message: types.Message):
    records = get_all_info()
    if not records:
        await message.answer("Список пока пуст. Заполните анкету через /form")
        return

    for name, age, hobby, movie_title, genre in records:
        await message.answer(
            f"Имя: {name}\n"
            f"Возраст: {age}\n"
            f"Хобби: {hobby}\n"
            f"Любимый фильм: {movie_title} ({genre})"
        )
