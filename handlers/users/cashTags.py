from aiogram import F, types

from loader import dp


@dp.message(F.text.startswith('$'))
async def cashtags(message: types.Message):
    await message.reply(f"{message.text} is a cash tag")