import 【entity-discord¦canonical_name=discord】
from 【entity-discord¦canonical_name=discord】.ext import commands
import os
import random

intents = 【entity-discord¦canonical_name=discord】.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    print("VELORA is ready")
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} commands")
    except Exception as e:
        print(e)

@bot.tree.command(name="start", description="Start VELORA")
async def start(interaction: 【entity-discord¦canonical_name=discord】.Interaction):
    await interaction.response.send_message("✨ Welcome to VELORA — A little universe, entirely yours.")

@bot.tree.command(name="help", description="Show VELORA commands")
async def help_cmd(interaction: discord.Interaction):
    await interaction.response.send_message("Commands:\n/start - Start\n/help - Help\n/ping - Ping\n/vibe - Random vibe")

@bot.tree.command(name="ping", description="Check bot ping")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(f"Pong! {round(bot.latency*1000)}ms")

@bot.tree.command(name="vibe", description="Get a random vibe")
async def vibe(interaction: discord.Interaction):
    vibes = ["cozy cafe vibes ☕", "late night chill 🌙", "soft golden hour ✨", "peaceful euphoria 💫"]
    await interaction.response.send_message(random.choice(vibes))

bot.run(os.getenv("TOKEN"))
