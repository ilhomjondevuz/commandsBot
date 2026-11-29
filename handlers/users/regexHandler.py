from aiogram import F, types

from loader import dp


@dp.message(F.text.regexp(r'[^@ \t\r\n]+@[^@ \t\r\n]+\.[^@ \t\r\n]+'))
async def regexHandler(message: types.Message):
    await message.reply(f"{message.text} bu email")