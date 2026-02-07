from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

user = Router()

@user.message(CommandStart())
async def launch(message: Message):
    await message.answer("Здраствуйте, давай проверим ваши знания ПДД!")