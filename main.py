from aiogram import Bot, Dispatcher, Router, F
from aiogram.types import Message
from aiogram.filters import Command
import asyncio
import logging
from decouple import config
from datetime import datetime
import random

token_bot = config("TOKEN")

bot = Bot(token=token_bot)
router = Router()

@router .message(Command('start'))
async def start_handler(message: Message):
	await message.answer('Привет. Что хотел?')

@router .message(F.text == 'привет')
async def hello_handler(message: Message):
	await message.answer(f'Привет. Твой телеграм ID - {message.from_user.id}')

@router.message(Command('time'))
async def time_handler(message: Message):
	now = datetime.now().strftime('%d.%m.%Y %H:%M')
	await message.answer(f'Сейчас: {now}')

@router .message(Command('random'))
async def random_handler(message: Message):
	number = random.randint(1, 100)
	await message.answer(f'Твое случайное число: {number}')

async def main():
	dp = Dispatcher()
	dp.include_router(router=router)
	await dp.start_polling(bot)

if __name__ =='__main__':
	logging.basicConfig(level=logging.INFO)
	asyncio.run(main())
