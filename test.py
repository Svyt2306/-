import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True  # ОБЯЗАТЕЛЬНО

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print("Бот успешно запущен!")
    print(f"Залогинен как: {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong")

TOKEN = os.getenv("DISCORD_TOKEN")

if TOKEN is None:
    raise RuntimeError("Токен не найден! Проверь переменную окружения.")

bot.run(TOKEN)
