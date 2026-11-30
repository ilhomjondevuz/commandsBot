from aiogram import types
from aiogram.filters import Command

from filters.private_message import PrivateMessageFilter
from loader import dp


@dp.message(PrivateMessageFilter(), Command('help'))
async def bot_help(message: types.Message):
    text = ("Buyruqlar: ",
            "/start - Botni ishga tushirish",
            "/help - Yordam")
    
    await message.answer("\n".join(text))
