import sqlite3
from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext

router = Router()

def init_db():
    conn = sqlite3.connect("cafe.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS drinks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            price INTEGER,
            description TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

class DrinkForm(StatesGroup):
    name = State()
    price = State()
    description = State()

@router.message(Command("add_product"))
async def start_add_product(message: Message, state: FSMContext):
    await state.set_state(DrinkForm.name)
    await message.answer("Шаг 1/3. Введите название напитка:")

@router.message(DrinkForm.name)
async def process_name(message: Message, state: FSMContext):
    if not message.text:
        await message.answer("Пожалуйста, введите название напитка текстом (не фото и не стикер):")
        return

    await state.update_data(name=message.text)
    await state.set_state(DrinkForm.price)
    await message.answer("Шаг 2/3. Введите цену напитка (числом):")

@router.message(DrinkForm.price)
async def process_price(message: Message, state: FSMContext):
    if not message.text or not message.text.isdigit():
        await message.answer("Цена должна быть числом! Попробуйте еще раз:")
        return

    await state.update_data(price=int(message.text))
    await state.set_state(DrinkForm.description)
    await message.answer("Шаг 3/3. Введите описание напитка:")

@router.message(DrinkForm.description)
async def process_description(message: Message, state: FSMContext):
    if not message.text:
        await message.answer("Введите описание напитка текстом:")
        return

    await state.update_data(description=message.text)
    data = await state.get_data()

    conn = sqlite3.connect("cafe.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO drinks (name, price, description) VALUES (?, ?, ?)",
        (data["name"], data["price"], data["description"])
    )
    conn.commit()
    conn.close()

    await message.answer(
        f"✅ Напиток добавлен в базу!\n"
        f"Название: {data['name']}\n"
        f"Цена: {data['price']} сом\n"
        f"Описание: {data['description']}"
    )
    await state.clear()
