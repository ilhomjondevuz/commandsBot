from aiogram import F, types

from filters.private_message import PrivateMessageFilter
from loader import dp


@dp.message(PrivateMessageFilter(), F.text.startswith('#'))
async def video_langer_than_60seconds(message: types.Message):
    await message.reply(f"This is a Hashtag")