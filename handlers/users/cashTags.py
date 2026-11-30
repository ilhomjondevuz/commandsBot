from aiogram import F, types

from filters.private_message import PrivateMessageFilter
from loader import dp


@dp.message(PrivateMessageFilter(), F.text.startswith('$'))
async def cashtags(message: types.Message):
    await message.reply(f"{message.text} is a cash tag")