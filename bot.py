import os
import asyncio
from dotenv import load_dotenv
import discord
from discord.ext import commands

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# Configure intents: message_content, reactions and members enabled
intents = discord.Intents.default()
intents.message_content = True
intents.reactions = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")
    print("------")

async def _load_cogs():
    """Load all cogs from the cogs/ directory."""
    for filename in sorted(os.listdir(os.path.join(os.path.dirname(__file__), "cogs"))):
        if filename.endswith(".py") and not filename.startswith("__"):
            ext = f"cogs.{filename[:-3]}"
            try:
                await bot.load_extension(ext)
                print(f"Loaded extension: {ext}")
            except Exception as e:
                print(f"Failed to load extension {ext}: {e}")

async def main():
    if not TOKEN:
        print("DISCORD_TOKEN not set in .env")
        return
    async with bot:
        await _load_cogs()
        await bot.start(TOKEN)

if __name__ == "__main__":
    asyncio.run(main())