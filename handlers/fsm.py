from aiogram import Router, types
from aiogram.filters import Command
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from database.main_db import add_movie

router = Router()


class MovieForm(StatesGroup):
    title = State()
    genre = State()
    rating = State()


@router.message(Command("form"))
async def start_form(message: types.Message, state: FSMContext):
    await state.set_state(MovieForm.title)
    await message.answer("Шаг 1/3. Введи название фильма:")


@router.message(MovieForm.title)
async def process_title(message: types.Message, state: FSMContext):
    await state.update_data(title=message.text)
    await state.set_state(MovieForm.genre)
    await message.answer("Шаг 2/3. Укажи жанр фильма:")


@router.message(MovieForm.genre)
async def process_genre(message: types.Message, state: FSMContext):
    await state.update_data(genre=message.text)
    await state.set_state(MovieForm.rating)
    await message.answer("Шаг 3/3. Поставь оценку от 1 до 10:")


@router.message(MovieForm.rating)
async def process_rating(message: types.Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Оценка должна быть числом! Попробуй еще раз:")
        return

    await state.update_data(rating=message.text)
    data = await state.get_data()

    add_movie(
        title=data['title'],
        genre=data['genre'],
        rating=int(data['rating'])
    )

    await message.answer(
        f"Фильм сохранен в базу!\n"
        f"Фильм: {data['title']}\n"
        f"Жанр: {data['genre']}\n"
        f"Оценка: {data['rating']}"
    )
    await state.clear()