from aiogram import types, F
from aiogram.enums import ContentType

from loader import dp


@dp.message(F.video)
@dp.message(F.video.duration > 60)
async def video_langer_than_60seconds(message: types.Message):
    await message.reply(f"Bu video 60sekunddan uzun")

@dp.message(F.content_type == ContentType.VIDEO_NOTE)
async def video(message: types.Message):
    await message.reply("Bu video note")

@dp.message(F.content_type == ContentType.STICKER)
async def sticker(message: types.Message):
    await message.answer("Bu sticker")

@dp.message(F.content_type == ContentType.GAME)
async def game(message: types.Message):
    await message.reply("Bu game. Boshladikmi?")

@dp.message(F.GIF)
async def gif(message: types.Message):
    await message.reply(f"Bu gif yoki GIF")

@dp.message(F.content_type == ContentType.ANY)
async def any_content_filter(message: types.Message):
    await message.answer(f"Bu any")

@dp.message(F.content_type == ContentType.VOICE)
async def voice(message: types.Message):
    await message.reply("Yaxshi eshitmadim!")