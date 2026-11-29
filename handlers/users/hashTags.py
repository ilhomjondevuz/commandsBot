from aiogram import F, types

from loader import dp


@dp.message(F.text.startswith('#'))
async def video_langer_than_60seconds(message: types.Message):
    await message.reply(f"This is a Hashtag")