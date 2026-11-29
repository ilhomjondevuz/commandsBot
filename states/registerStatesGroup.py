from aiogram.fsm.state import StatesGroup, State


class RegisterStatesGroup(StatesGroup):
    fullname = State()
    email = State()
    phone = State()
    photo = State()