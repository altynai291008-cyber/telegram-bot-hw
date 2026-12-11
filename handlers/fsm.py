from aiogram import Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database.main_db import add_user, add_movie

router = Router()


class UserMovieForm(StatesGroup):
    name = State()
    age = State()
    hobby = State()
    movie_title = State()
    genre = State()


@router.message(Command("form"))
async def start_form(message: types.Message, state: FSMContext):
    await state.set_state(UserMovieForm.name)
    await message.answer("Шаг 1/5. Введите ваше имя:")


@router.message(UserMovieForm.name)
async def process_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(UserMovieForm.age)
    await message.answer("Шаг 2/5. Введите ваш возраст:")


@router.message(UserMovieForm.age)
async def process_age(message: types.Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Возраст должен быть числом! Попробуйте еще раз:")
        return
    await state.update_data(age=int(message.text))
    await state.set_state(UserMovieForm.hobby)
    await message.answer("Шаг 3/5. Введите ваше хобби:")


@router.message(UserMovieForm.hobby)
async def process_hobby(message: types.Message, state: FSMContext):
    await state.update_data(hobby=message.text)
    await state.set_state(UserMovieForm.movie_title)
    await message.answer("Шаг 4/5. Введите название любимого фильма:")


@router.message(UserMovieForm.movie_title)
async def process_movie_title(message: types.Message, state: FSMContext):
    await state.update_data(movie_title=message.text)
    await state.set_state(UserMovieForm.genre)
    await message.answer("Шаг 5/5. Укажите жанр этого фильма:")


@router.message(UserMovieForm.genre)
async def process_genre(message: types.Message, state: FSMContext):
    await state.update_data(genre=message.text)
    data = await state.get_data()

    user_id = add_user(
        name=data["name"],
        age=data["age"],
        hobby=data["hobby"]
    )
    add_movie(
        user_id=user_id,
        movie_title=data["movie_title"],
        genre=data["genre"]
    )

    await message.answer(
        f"Анкета сохранена!\n"
        f"Имя: {data['name']}\n"
        f"Возраст: {data['age']}\n"
        f"Хобби: {data['hobby']}\n"
        f"Любимый фильм: {data['movie_title']} ({data['genre']})"
    )
    await state.clear()