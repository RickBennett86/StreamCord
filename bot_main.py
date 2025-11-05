from bot import bot
import os
import asyncio

# Inicia o bot de forma assíncrona
async def main():
    await bot.start(os.getenv("DISCORD_TOKEN"))

if __name__ == "__main__":
    asyncio.run(main())
