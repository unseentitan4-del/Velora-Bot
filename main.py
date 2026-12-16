import discord
from discord import app_commands
from discord.ext import commands
import os, json, io, aiohttp
from PIL import Image, ImageDraw, ImageFont

# ===== VELORA - FULL NEW CODE =====
BANNER_URL = "https://media.discordapp.net/attachments/1580476092890882200/1582773460743229512/are-majh-nahi-banner-default-set-like-jevha-profil.webp?ex=6b23f827&is=6b22a6a7&hm=a909ab1d025b7b58b547395bc79fa84b6d6c7e283851c72429f776210a3f6909&format=webp&width=1104&height=621"

TOKEN = os.getenv("TOKEN")
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)
tree = bot.tree

# ===== PROFILE SAVE - restart zalyavar pan rahnar =====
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

# ===== FONT =====
def get_font(size, bold=False):
    try:
        name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
        return ImageFont.truetype(name, size)
    except:
        return ImageFont.load_default()

# ===== CARD BANAVNE - DEFAULT BANNER + TYACHA USER CHI INFO =====
async def make_card(user, data):
    async with aiohttp.ClientSession() as s:
        async with s.get(BANNER_URL) as r:
            banner_data = await r.read()
        # avatar
        try:
            async with s.get(str(user.display_avatar.url)) as r2:
                avatar_data = await r2.read()
            avatar = Image.open(io.BytesIO(avatar_data)).convert("RGB").resize((220, 220))
        except:
            avatar = Image.new("RGB", (220, 220), (100, 80, 140))

    bg = Image.open(io.BytesIO(banner_data)).convert("RGB").resize((1200, 675))
    draw = ImageDraw.Draw(bg)

    # avatar circle
    mask = Image.new("L", (220, 220), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse((0, 0, 220, 220), fill=255)
    bg.paste(avatar, (170, 205), mask)

    name = data.get("name", user.display_name)
    vibe = data.get("vibe", "a universe nobody knows")
    color = data.get("color", "lavender")
    level = data.get("level", 1)
    xp = data.get("xp", 320)

    big = get_font(88, True)
    mid = get_font(40, False)
    small = get_font(32, False)

    # BIG BANNER TYPE NAME
    draw.text((445, 180), name.upper(), font=big, fill=(255, 249, 245))
    draw.text((445, 305), f"Vibe: {vibe}", font=mid, fill=(255, 235, 255))
    draw.text((445, 365), f"Fav Color: {color}", font=mid, fill=(220, 200, 255))
    draw.text((445, 425), f"Member: {name}", font=mid, fill=(255, 249, 245))
    draw.text((445, 495), f"Level {level}", font=small, fill=(255, 255, 255))
    draw.text((880, 495), f"{xp} / 1000 XP", font=small, fill=(255, 255, 255))

    # XP BAR
    draw.rectangle([445, 540, 1045, 565], fill=(60, 60, 60))
    fill_w = int(600 * min(xp, 1000) / 1000)
    draw.rectangle([445, 540, 445 + fill_w, 565], fill=(187, 166, 232))

    buf = io.BytesIO()
    bg.save(buf, format="PNG")
    buf.seek(0)
    return discord.File(buf, filename="velora_profile.png")

# ===== BOT READY =====
@bot.event
async def on_ready():
    await tree.sync()
    print(f"VELORA online as {bot.user}")
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="your universe ✦"))

# ===== /start - PROFILE BANAVNE =====
@tree.command(name="start", description="Create your VELORA profile")
@app_commands.describe(name="Tujh nav", vibe="Tuji vibe", color="Tujha fav color")
async def start(interaction: discord.Interaction, name: str, vibe: str, color: str):
    uid = str(interaction.user.id)
    profiles[uid] = {"name": name, "vibe": vibe, "color": color, "level": 1, "xp": 320}
    save(profiles)
    file = await make_card(interaction.user, profiles[uid])
    await interaction.response.send_message(f"✦ Welcome to your universe, **{name}** ✦", file=file)

# ===== /profile - CARD BAGHNE =====
@tree.command(name="profile", description="See your VELORA profile card")
async def profile(interaction: discord.Interaction):
    uid = str(interaction.user.id)
    if uid not in profiles:
        await interaction.response.send_message("Pehle `/start` ne profile banav!", ephemeral=True)
        return
    await interaction.response.defer()
    file = await make_card(interaction.user, profiles[uid])
    await interaction.followup.send(file=file)

# ===== EXTRA =====
@tree.command(name="ping", description="Check VELORA")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(f"✦ VELORA is here • {round(bot.latency*1000)}ms")

@tree.command(name="help", description="VELORA commands")
async def help_cmd(interaction: discord.Interaction):
    await interaction.response.send_message("✦ **VELORA** ✦\n`/start` - profile banav\n`/profile` - tuji card bagh\n`/ping` - bot check")

bot.run(TOKEN)
