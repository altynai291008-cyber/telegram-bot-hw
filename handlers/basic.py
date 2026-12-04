from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

router = Router()

main_buttons = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="/menu")]
    ],
    resize_keyboard=True
)

about_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="О нас", callback_data="about")]
    ]
)

@router.message(Command("start"))
async def start_handler(message: Message):
    await message.answer(
        "Добро пожаловать в наше уютное кафе! Выберите действие:",
        reply_markup=main_buttons
    )
    await message.answer(
        "Узнайте больше о нашем заведении:",
        reply_markup=about_kb
    )

@router.message(Command("menu"))
async def menu_handler(message: Message):
    await message.answer(
        "📋 Список доступных команд:\n"
        "/start — Запустить бота\n"
        "/menu — Показать список команд\n"
        "/add_product — Добавить новый напиток в меню"
    )

@router.message(F.text.lower() == "пока")
async def bye_handler(message: Message):
    await message.answer("До встречи!")

@router.callback_query(F.data == "about")
async def about_callback(callback: CallbackQuery):
    await callback.message.answer(
        "☕ Наше кафе — это место с самым ароматным кофе, свежей выпечкой и уютной атмосферой в самом центре города!"
    )
    await callback.answer()
