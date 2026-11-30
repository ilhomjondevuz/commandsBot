from aiogram import types
from aiogram.filters import CommandStart, CommandObject

from filters.private_message import PrivateMessageFilter
from loader import dp


@dp.message(PrivateMessageFilter(), CommandStart(deep_link=True))
async def bot_start(message: types.Message, command: CommandObject):
    await message.answer(f"Salom, {message.from_user.full_name}!.\nSizni {command.args} taklif qildi.\nRo'yxatdan o'tish uchun /start komandani yuboring")

@dp.message(PrivateMessageFilter(), CommandStart())
async def bot_start(message: types.Message):
    await message.answer(f"Salom, {message.from_user.full_name}!\nRo'yxatdan o'tish uchun /register komandani yuboring")