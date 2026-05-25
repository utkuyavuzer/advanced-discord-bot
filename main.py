import discord
from discord.ext import commands
import json
import asyncio
import os

with open('config.json', 'r') as f:
    config = json.load(f)

intents = discord.Intents.default()
intents.message_content = True  
intents.members = True          

bot = commands.Bot(command_prefix=config['prefix'], intents=intents)

@bot.event
async def on_ready():
    print(f'🚀 Bot başarıyla aktif oldu: {bot.user.name}')
    print('-------------------------------------------')

async def load_extensions():
    for filename in os.listdir('./cogs'):
        if filename.endswith('.py'):
            await bot.load_extension(f'cogs.{filename[:-3]}')
            print(f'📦 Modül Yüklendi: {filename}')

async def main():
    async with bot:
        await load_extensions()
        await bot.start(config['token'])

if __name__ == "__main__":
    asyncio.run(main())