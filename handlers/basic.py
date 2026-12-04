from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from datetime import datetime
import random

router = Router()

@router.message(Command('start'))
async def start_handler(message: Message):
    await message.answer('Привет. Что хотел?')

@router.message(F.text == 'привет')
async def hello_handler(message: Message):
    await message.answer(f'Привет. Твой телеграм ID - {message.from_user.id}')

@router.message(Command('time'))
async def time_handler(message: Message):
    now = datetime.now().strftime('%d.%m.%Y %H:%M')
    await message.answer(f'Сейчас: {now}')

@router.message(Command('random'))
async def random_handler(message: Message):
    number = random.randint(1, 100)
    await message.answer(f'Твое случайное число: {number}')
