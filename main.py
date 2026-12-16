# =====================================================
#  VELORA - EUPHORIA SOCIETY
#  main.py - FULL VERSION
#  Features:
#  - /start, /profile, /ping, /help
#  - /moveall with 【entity-Discord¦canonical_name=Discord】 VC dropdown
#  - Banner + Embed Profile
# =====================================================

import 【entity-discord¦canonical_name=Discord】
from 【entity-discord¦canonical_name=Discord】 import app_commands
from 【entity-discord¦canonical_name=Discord】.ext import commands
import os
import json

# =====================================================
#  1. SETTINGS
# =====================================================

# Tujha banner - toch, change nahi kela
BANNER_URL = "https://media.discordapp.net/attachments/1580476092890882200/1582773460743229512/are-majh-nahi-banner-default-set-like-jevha-profil.webp?ex=6b23f827&is=6b22a6a7&hm=a909ab1d025b7b58b547395bc79fa84b6d6c7e283851c72429f776210a3f6909&format=webp&width=1104&height=621"

# Bot-Hosting madhe TOKEN env madhe ahe
TOKEN = os.getenv("TOKEN")

# Intents - VC + Members sathi lagtat
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.voice_states = True
intents.guilds = True
intents.presences = False

# Bot setup - Prefix . ahe, pan move sathi slash vaprtoy
bot = commands.Bot(command_prefix=(".", "!"), intents=intents)
tree = bot.tree

# =====================================================
#  2. VC LIST - ID SAGLE
# =====================================================

# Saglya VC che ID - junech
CHANNELS = {
    "lounge1": 1577694526385029273,
    "lounge2": 1577694608559706304,
    "lounge3": 1577694977549533314,
    "lounge4": 1577695121695318046,
    "hangout": 1577750394942128211,
    "melancholy": 1577970711241293925,
    "artist": 1579434695630913576,
    "stage": 1578291284332777634,
    "roblox": 1581051434529464360,
    "amongus": 1581051519095013446,
    "freefire": 1581051613731102720,
    "minecraft": 1581051723814801590,
    "valorant": 1581051824570503329,
    "gta": 1581236592620732456,
    "codm": 1581236859433001030,
    "fortnite": 1581237256683782155,
}

# Fancy font - toch font, change nahi
FANCY = {
    "lounge1": "ʚ . lounge ¹ ᵛᶜ . 🛋",
    "lounge2": "ʚ . lounge ² ᵛᶜ . 🛋",
    "lounge3": "ʚ . lounge ³ ᵛᶜ . 🛋",
    "lounge4": "ʚ . lounge ⁴ ᵛᶜ . 🛋",
    "hangout": "ʚ . hangout ᵛᶜ . 🎧",
    "melancholy": "ʚ . euphoria・melancholy ᵛᶜ . 🥀",
    "artist": "ʚ . artist ᵛᶜ . 🎙",
    "stage": "ʚ . the stage . 🔴",
    "roblox": "ʚ . roblox ᵛᶜ . 🧱",
    "amongus": "ʚ . among us ᵛᶜ . 👽",
    "freefire": "ʚ . free fire ᵛᶜ . 🔥",
    "minecraft": "ʚ . minecraft ᵛᶜ . ⛏",
    "valorant": "ʚ . valorant ᵛᶜ . 🎯",
    "gta": "ʚ . gta v ᵛᶜ . 🚙",
    "codm": "ʚ . codm ᵛᶜ . 💥",
    "fortnite": "ʚ . fortnite ᵛᶜ . 🌀",
}

# =====================================================
#  3. PROFILE SAVE - JSON
# =====================================================

FILE = "profiles.json"

def load_profiles():
    # Jar file asel tar load kar, nasel tar empty
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                data = json.load(f)
                if isinstance(data, dict):
                    return data
        except:
            return {}
    return {}

def save_profiles():
    # Profiles save kar
    with open(FILE, "w") as f:
        json.dump(profiles, f, indent=2)

profiles = load_profiles()

# =====================================================
#  4. XP BAR
# =====================================================

def xp_bar(xp):
    # 1000 XP madhe kiti bharla te dakhavto
    total = 1000
    percent = xp / total
    if percent > 1:
        percent = 1
    filled = int(percent * 10)
    empty = 10 - filled
    bar = "▬" * filled + "▭" * empty
    return bar

def get_level(xp):
    # XP varun level kadhto
    if xp < 1000:
        return 1
    elif xp < 2500:
        return 2
    elif xp < 5000:
        return 3
    else:
        return 4

# =====================================================
#  5. PROFILE EMBED - BANNER + INFO
# =====================================================

def make_embed(user, data):
    # Data madhun values ghe
    name = data.get("name", user.display_name)
    vibe = data.get("vibe", "a universe nobody knows")
    color = data.get("color", "lavender")
    level = data.get("level", 1)
    xp = data.get("xp", 320)

    # Embed banavto
    e = discord.Embed(
        title=f"✦ {name.upper()} ✦",
        description="A little universe, entirely yours.",
        color=0xB9A7E8
    )

    # Avatar - ujvya bajula
    e.set_thumbnail(url=user.display_avatar.url)

    # Banner - khali motha
    e.set_image(url=BANNER_URL)

    # Fields - neat organised
    e.add_field(name="🌙  Vibe", value=vibe, inline=False)
    e.add_field(name="🎨  Fav Color", value=color, inline=True)
    e.add_field(name="👤  Member", value=name, inline=True)
    e.add_field(name="⭐  Level", value=f"Level {level}", inline=True)
    e.add_field(name="✨  XP", value=f"{xp} / 1000\n{xp_bar(xp)}", inline=False)

    # Footer
    e.set_footer(text="VELORA • EUPHORIA SOCIETY")
    e.set_author(name="VELORA PROFILE", icon_url=user.display_avatar.url)

    return e

# =====================================================
#  6. BOT READY
# =====================================================

@bot.event
async def on_ready():
    # Slash sync kar
    await tree.sync()
    print(f"VELORA online as {bot.user}")
    print(f"VELORA is ready - {len(profiles)} profiles loaded")

    # Status set kar
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="your universe ✦"
        )
    )

# =====================================================
#  7. SLASH - /start
# =====================================================

@tree.command(name="start", description="Create your VELORA profile")
@app_commands.describe(
    name="Your name",
    vibe="Your vibe",
    color="Your fav color"
)
async def start(interaction: 【entity-discord¦canonical_name=Discord】.Interaction, name: str, vibe: str, color: str):
    uid = str(interaction.user.id)

    # Profile create kar
    profiles[uid] = {
        "name": name,
        "vibe": vibe,
        "color": color,
        "level": 1,
        "xp": 320
    }
    save_profiles()

    await interaction.response.send_message(
        f"✦ Welcome to your universe, **{name}** ✦",
        embed=make_embed(interaction.user, profiles[uid])
    )

# =====================================================
#  8. SLASH - /profile
# =====================================================

@tree.command(name="profile", description="See your VELORA profile")
async def profile(interaction: discord.Interaction):
    uid = str(interaction.user.id)

    if uid not in profiles:
        await interaction.response.send_message(
            "Create your profile first with `/start`!",
            ephemeral=True
        )
        return

    await interaction.response.send_message(
        embed=make_embed(interaction.user, profiles[uid])
    )

# =====================================================
#  9. SLASH - /ping
# =====================================================

@tree.command(name="ping", description="Check VELORA")
async def ping(interaction: discord.Interaction):
    latency = round(bot.latency * 1000)
    await interaction.response.send_message(
        f"✦ VELORA is here • {latency}ms"
    )

# =====================================================
#  10. SLASH - /help
# =====================================================

@tree.command(name="help", description="VELORA commands")
async def help_cmd(interaction: discord.Interaction):
    await interaction.response.send_message(
        "✦ **VELORA** ✦\n"
        "\n"
        "`/start` - Create profile\n"
        "`/profile` - See your profile\n"
        "`/ping` - Check bot\n"
        "`/moveall` - Move all from your VC to selected VC\n"
        "\n"
        "✦ EUPHORIA SOCIETY ✦"
    )

# =====================================================
#  11. SLASH - /moveall + CHOTA DROPDOWN
#  1st: /moveall
#  2nd: Discord cha VC dropdown - toch font madhe channel nav
#  Tu jya VC madhe ahes, tithe madhlech lok move hotil
# =====================================================

@tree.command(name="moveall", description="Move all members from your VC to selected VC")
@app_commands.describe(channel="Select where to move")
async def moveall(interaction: 【entity-discord¦canonical_name=Discord】.Interaction, channel: 【entity-discord¦canonical_name=Discord】.VoiceChannel):
    # 1. Tu VC madhe ahes ka check kar
    if not interaction.user.voice or not interaction.user.voice.channel:
        await interaction.response.send_message(
            "Join a VC first, then use `/moveall`!",
            ephemeral=True
        )
        return

    # 2. Target channel ghe
    target = channel
    my_channel = interaction.user.voice.channel

    # 3. Jar toch VC asel tar
    if my_channel.id == target.id:
        await interaction.response.send_message(
            "You are already in this VC!",
            ephemeral=True
        )
        return

    # 4. Jar koni nasel tar
    if len(my_channel.members) == 0:
        await interaction.response.send_message(
            f"No one is in **{my_channel.name}**!",
            ephemeral=True
        )
        return

    # 5. Saglyanna move kar
    count = 0
    failed = 0
    for member in list(my_channel.members):
        try:
            await member.move_to(target)
            count += 1
        except discord.Forbidden:
            failed += 1
        except Exception:
            failed += 1

    # 6. Reply de
    await interaction.response.send_message(
        f"✦ Moved {count} members from **{my_channel.name}** to **{target.name}**!"
    )

# =====================================================
#  12. RUN
# =====================================================

bot.run(TOKEN)
