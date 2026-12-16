import os
import discord
from discord.ext import commands
from discord import app_commands

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"VELORA Online - {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} commands")
    except Exception as e:
        print(e)
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="【entity-EUPHORIA¦canonical_name=EUPHORIA】 SOCIETY"))

@bot.tree.command(name="start", description="Start your VELORA journey")
async def start(interaction: discord.Interaction):
    embed = discord.Embed(
        title="✦ Welcome to VELORA ✦",
        description="Your aesthetic space is ready.\n\n**Use /help to see all commands**\n\nSoft vibes, premium feel, only for 【entity-EUPHORIA¦canonical_name=EUPHORIA】.",
        color=0xFFF6E5
    )
    embed.set_footer(text="VELORA • 【entity-EUPHORIA¦canonical_name=EUPHORIA】 SOCIETY")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="help", description="See all VELORA commands")
async def help_cmd(interaction: discord.Interaction):
    embed = discord.Embed(
        title="✦ VELORA • Commands ✦",
        description="**/start** - Welcome message\n**/help** - All commands\n**/ping** - Check bot speed\n**/vibe** - Random aesthetic vibe",
        color=0xD4AF37
    )
    embed.set_footer(text="VELORA • Made for EUPHORIA")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="ping", description="Check VELORA speed")
async def ping(interaction: discord.Interaction):
    embed = discord.Embed(
        title="Pong!",
        description=f"Latency: `{round(bot.latency * 1000)}ms`",
        color=0xFFFFFF
    )
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="vibe", description="Get a random VELORA vibe")
async def vibe(interaction: discord.Interaction):
    import random
    vibes = [
        "slow morning, soft music, no rush",
        "late night talks, candle light, calm mind",
        "golden hour, pretty vibes, main character energy",
        "white + gold aesthetic, clean & premium",
        "lo-fi beats, cozy room, peaceful soul"
    ]
    embed = discord.Embed(
        title="✦ Your Vibe ✦",
        description=random.choice(vibes),
        color=0xFFF6E5
    )
    await interaction.response.send_message(embed=embed)

bot.run(TOKEN)
