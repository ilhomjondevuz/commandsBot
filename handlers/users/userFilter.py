from aiogram import types, F

from data.config import FILTER_USER_ID
from filters.private_message import PrivateMessageFilter
from loader import dp


@dp.message(PrivateMessageFilter(), lambda message: str(message.from_user.id) == FILTER_USER_ID)
async def user_filter(message: types.Message):
    await message.reply("Sizga yozishga ruxsat berilgan!")