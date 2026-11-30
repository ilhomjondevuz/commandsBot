from aiogram import types

from loader import bot


async def set_default_commands():
    commands = [
            types.BotCommand(command="start", description="Botni ishga tushurish/Starting the bot"),
            types.BotCommand(command="help", description="Yordam/Help"),
            types.BotCommand(command="register", description="Ro'yxatdan o'tish/Sign up"),
        ]
    await bot.set_my_commands(
        commands, types.BotCommandScopeDefault()
    )
