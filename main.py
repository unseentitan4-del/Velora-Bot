# =====================================================
#  VELORA - EUPHORIA SOCIETY
#  A little universe, entirely yours.
#  Banner var kahi lihit nahi - banner jasa ahe tasa
#  Info khali neat embed madhe
# =====================================================

import discord
from discord import app_commands
from discord.ext import commands
import os
import json

# =====================================================
#  1. SETTINGS
# =====================================================

# Tuji dileli image link - hech banner yenar
BANNER_URL = "https://media.discordapp.net/attachments/1580476092890882200/1582773460743229512/are-majh-nahi-banner-default-set-like-jevha-profil.webp?ex=6b23f827&is=6b22a6a7&hm=a909ab1d025b7b58b547395bc79fa84b6d6c7e283851c72429f776210a3f6909&format=webp&width=1104&height=621"

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)
tree = bot.tree

# =====================================================
#  2. PROFILE SAVE - Restart zalyavar pan rahnar
# =====================================================

FILE = "profiles.json"

def load():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return {}

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

profiles = load()

# =====================================================
#  3. XP BAR
# =====================================================

def xp_bar(xp):
    filled = int(xp / 1000 * 10)
    return "▬" * filled + "▭" * (10 - filled)

# =====================================================
#  4. PROFILE EMBED - Neat, Organised
# =====================================================

def make_embed(user, data):
    name = data.get("name", user.display_name)
    vibe = data.get("vibe", "a universe nobody knows")
    color = data.get("color", "lavender")
    level = data.get("level", 1)
    xp = data.get("xp", 320)

    e = discord.Embed(
        title=f"✦ {name.upper()} ✦",
        description="A little universe, entirely yours.",
        color=0xB9A7E8
    )

    # Left la avatar
    e.set_thumbnail(url=user.display_avatar.url)

    # Var banner - jasa ahe tasa
    e.set_image(url=BANNER_URL)

    # Khali neat info - line by line, mess nahi
    e.add_field(name="🌙  Vibe", value=vibe, inline=False)
    e.add_field(name="🎨  Fav Color", value=color, inline=True)
    e.add_field(name="👤  Member", value=name, inline=True)
    e.add_field(name="⭐  Level", value=f"Level {level}", inline=True)
    e.add_field(name="✨  XP", value=f"{xp} / 1000\n{xp_bar(xp)}", inline=False)

    e.set_footer(text="VELORA • EUPHORIA SOCIETY")
    return e

# =====================================================
#  5. BOT READY
# =====================================================

@bot.event
async def on_ready():
    await tree.sync()
    print(f"VELORA online as {bot.user}")
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="your universe ✦"
        )
    )

# =====================================================
#  6. COMMANDS
# =====================================================

# /start - Profile banavne
@tree.command(name="start", description="Create your VELORA profile")
@app_commands.describe(
    name="Tujh nav",
    vibe="Tuji vibe",
    color="Tujha fav color"
)
async def start(interaction: discord.Interaction, name: str, vibe: str, color: str):
    uid = str(interaction.user.id)

    profiles[uid] = {
        "name": name,
        "vibe": vibe,
        "color": color,
        "level": 1,
        "xp": 320
    }
    save(profiles)

    await interaction.response.send_message(
        f"✦ Welcome to your universe, **{name}** ✦",
        embed=make_embed(interaction.user, profiles[uid])
    )

# /profile - Profile baghne
@tree.command(name="profile", description="See your VELORA profile")
async def profile(interaction: discord.Interaction):
    uid = str(interaction.user.id)

    if uid not in profiles:
        await interaction.response.send_message(
            "Pehle `/start` ne profile banav!",
            ephemeral=True
        )
        return

    await interaction.response.send_message(
        embed=make_embed(interaction.user, profiles[uid])
    )

# /ping - Bot check
@tree.command(name="ping", description="Check VELORA")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(
        f"✦ VELORA is here • {round(bot.latency * 1000)}ms"
    )

# /help - Commands list
@tree.command(name="help", description="VELORA commands")
async def help_cmd(interaction: discord.Interaction):
    await interaction.response.send_message(
        "✦ **VELORA** ✦\n"
        "`/start` - profile banav\n"
        "`/profile` - tuji profile bagh\n"
        "`/ping` - bot check"
    )

# =====================================================
#  7. RUN
# =====================================================

bot.run(TOKEN)
