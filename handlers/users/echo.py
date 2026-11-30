from aiogram import types
from aiogram.fsm.state import State

from filters.private_message import PrivateMessageFilter
from loader import dp


# Echo bot
@dp.message(PrivateMessageFilter(), State())
async def bot_echo(message: types.Message):
    await message.answer(message.text)
