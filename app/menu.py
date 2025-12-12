from aiogram import Bot
from aiogram.types import BotCommand, BotCommandScopeDefault

async def set_bot_commands(bot: Bot):
    commands = [
        BotCommand(command="/start", description="🚀 Запустить бота"),
        BotCommand(command="/help", description="❓ Помощь и вопросы"),
    ]
    await bot.set_my_commands(commands, BotCommandScopeDefault())