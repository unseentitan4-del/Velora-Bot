# =====================================================
#  VELORA - EUPHORIA SOCIETY
# =====================================================

import 【entity-discord¦canonical_name=discord】
from 【entity-discord¦canonical_name=discord】 import app_commands
from 【entity-discord¦canonical_name=discord】.ext import commands
import os
import json

# =====================================================
#  1. SETTINGS
# =====================================================

BANNER_URL = "https://media.discordapp.net/attachments/1580476092890882200/1582773460743229512/are-majh-nahi-banner-default-set-like-jevha-profil.webp?ex=6b23f827&is=6b22a6a7&hm=a909ab1d025b7b58b547395bc79fa84b6d6c7e283851c72429f776210a3f6909&format=webp&width=1104&height=621"

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.voice_states = True

bot = commands.Bot(command_prefix=(".", "!"), intents=intents)
tree = bot.tree

# =====================================================
#  2. VC LIST - SHORT NAME -> ID
# =====================================================

CHANNELS = {
    "lounge1": 1577694526385029273,
    "lounge2": 1577694608559706304,
    "lounge3": 1577694977549533314,
    "lounge4": 1577695121695318046,
    "hangout": 1577750394942128211,
    "melancholy": 1577970711241293925,
    "artist": 1579434695630913576,
    "stage": 1578291284332777634,
    "【entity-roblox¦canonical_name=Roblox】": 1581051434529464360,
    "amongus": 1581051519095013446,
    "freefire": 1581051613731102720,
    "【entity-minecraft¦canonical_name=Minecraft】": 1581051723814801590,
    "【entity-valorant¦canonical_name=Valorant】": 1581051824570503329,
    "gta": 1581236592620732456,
    "【entity-codm¦canonical_name=CODM】": 1581236859433001030,
    "【entity-fortnite¦canonical_name=Fortnite】": 1581237256683782155,
}

FANCY = {
    "lounge1": "ʚ . lounge ¹ ᵛᶜ . 🛋",
    "lounge2": "ʚ . lounge ² ᵛᶜ . 🛋",
    "lounge3": "ʚ . lounge ³ ᵛᶜ . 🛋",
    "lounge4": "ʚ . lounge ⁴ ᵛᶜ . 🛋",
    "hangout": "ʚ . hangout ᵛᶜ . 🎧",
    "melancholy": "ʚ . euphoria・melancholy ᵛᶜ . 🥀",
    "artist": "ʚ . artist ᵛᶜ . 🎙",
    "stage": "ʚ . the stage . 🔴",
    "【entity-roblox¦canonical_name=Roblox】": "ʚ . 【entity-roblox¦canonical_name=Roblox】 ᵛᶜ . 🧱",
    "amongus": "ʚ . among us ᵛᶜ . 👽",
    "freefire": "ʚ . free fire ᵛᶜ . 🔥",
    "minecraft": "ʚ . minecraft ᵛᶜ . ⛏",
    "valorant": "ʚ . valorant ᵛᶜ . 🎯",
    "gta": "ʚ . gta v ᵛᶜ . 🚙",
    "codm": "ʚ . codm ᵛᶜ . 💥",
    "fortnite": "ʚ . fortnite ᵛᶜ . 🌀",
}

# =====================================================
#  3. PROFILE SAVE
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
#  4. XP BAR
# =====================================================

def xp_bar(xp):
    filled = int(xp / 1000 * 10)
    return "▬" * filled + "▭" * (10 - filled)

# =====================================================
#  5. PROFILE EMBED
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
    e.set_thumbnail(url=user.display_avatar.url)
    e.set_image(url=BANNER_URL)
    e.add_field(name="🌙  Vibe", value=vibe, inline=False)
    e.add_field(name="🎨  Fav Color", value=color, inline=True)
    e.add_field(name="👤  Member", value=name, inline=True)
    e.add_field(name="⭐  Level", value=f"Level {level}", inline=True)
    e.add_field(name="✨  XP", value=f"{xp} / 1000\n{xp_bar(xp)}", inline=False)
    e.set_footer(text="VELORA • EUPHORIA SOCIETY")
    return e

# =====================================================
#  6. BOT READY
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
#  7. SLASH - PROFILE ONLY
# =====================================================

@tree.command(name="start", description="Create your VELORA profile")
@app_commands.describe(name="Your name", vibe="Your vibe", color="Your fav color")
async def start(interaction: discord.Interaction, name: str, vibe: str, color: str):
    uid = str(interaction.user.id)
    profiles[uid] = {"name": name, "vibe": vibe, "color": color, "level": 1, "xp": 320}
    save(profiles)
    await interaction.response.send_message(
        f"✦ Welcome to your universe, **{name}** ✦",
        embed=make_embed(interaction.user, profiles[uid])
    )

@tree.command(name="profile", description="See your VELORA profile")
async def profile(interaction: discord.Interaction):
    uid = str(interaction.user.id)
    if uid not in profiles:
        await interaction.response.send_message("Create your profile first with `/start`!", ephemeral=True)
        return
    await interaction.response.send_message(embed=make_embed(interaction.user, profiles[uid]))

@tree.command(name="ping", description="Check VELORA")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(f"✦ VELORA is here • {round(bot.latency * 1000)}ms")

@tree.command(name="help", description="VELORA commands")
async def help_cmd(interaction: discord.Interaction):
    await interaction.response.send_message(
        "✦ **VELORA** ✦\n"
        "`/start` - Create profile\n"
        "`/profile` - See your profile\n"
        "`/ping` - Check bot\n"
        "`.m @user` - Move one user to your VC\n"
        "`.moveall lounge1` - Move all from your VC to that VC"
    )

# =====================================================
#  8. DOT - .m @user
# =====================================================

@bot.command(name="m")
@commands.has_permissions(move_members=True)
async def move_user(ctx, member: discord.Member):
    if not ctx.author.voice or not ctx.author.voice.channel:
        await ctx.send("Join a VC first, then use `.m`!")
        return
    if not member.voice or not member.voice.channel:
        await ctx.send(f"{member.mention} is not in any VC!")
        return
    try:
        await member.move_to(ctx.author.voice.channel)
        await ctx.send(f"✦ Moved {member.mention} to **{ctx.author.voice.channel.name}**!")
    except discord.Forbidden:
        await ctx.send("Bot does not have Move Members permission!")
    except Exception as e:
        await ctx.send(f"Could not move: {e}")

@move_user.error
async def move_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("You do not have Move Members permission!")
    elif isinstance(error, commands.MemberNotFound):
        await ctx.send("User not found! Use like this: `.m @user`")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("Use like this: `.m @user`")

# =====================================================
#  9. DOT - .moveall <short name>
#  YOUR VC -> TARGET VC
# =====================================================

@bot.command(name="moveall")
@commands.has_permissions(move_members=True)
async def moveall(ctx, *, name: str = None):
    if not ctx.author.voice or not ctx.author.voice.channel:
        await ctx.send("Join a VC first, then use `.moveall`!")
        return
    if name is None:
        await ctx.send("Use like this: `.moveall lounge1`")
        return

    key = name.lower().replace(" ", "")
    target_id = CHANNELS.get(key)

    if target_id is None:
        await ctx.send(f"Channel not found: **{name}**! Try: `.moveall lounge1`")
        return

    target = ctx.guild.get_channel(target_id)
    if target is None:
        await ctx.send("Channel not found!")
        return

    my_channel = ctx.author.voice.channel

    if my_channel.id == target.id:
        await ctx.send("You are already in this VC!")
        return

    if len(my_channel.members) == 0:
        await ctx.send(f"No one is in **{my_channel.name}**!")
        return

    count = 0
    for member in list(my_channel.members):
        try:
            await member.move_to(target)
            count += 1
        except:
            pass

    fancy = FANCY.get(key, target.name)
    await ctx.send(f"✦ Moved {count} members from **{my_channel.name}** to **{fancy}**!")

@moveall.error
async def moveall_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("You do not have Move Members permission!")

# =====================================================
#  10. RUN
# =====================================================

bot.run(TOKEN)
