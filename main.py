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

【entity-TOKEN¦canonical_name=TOKEN】 = os.getenv("【entity-TOKEN¦canonical_name=TOKEN】")

intents = 【entity-discord¦canonical_name=discord】.Intents.default()
intents.message_content = True
intents.members = True
intents.voice_states = True

bot = commands.Bot(command_prefix=(".", "!"), intents=intents)
tree = bot.tree

# =====================================================
#  2. PROFILE SAVE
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
#  4. PROFILE EMBED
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
#  6. SLASH COMMANDS - PROFILE
# =====================================================

@tree.command(name="start", description="Create your VELORA profile")
@app_commands.describe(name="Your name", vibe="Your vibe", color="Your fav color")
async def start(interaction: 【entity-discord¦canonical_name=discord】.Interaction, name: str, vibe: str, color: str):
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
        "`/moveall` - Move all from your VC to selected VC\n"
        "`.m @user` - Move one user to your VC"
    )

# =====================================================
#  7. /moveall + CHANNEL DROPDOWN
#  1st: /moveall
#  2nd: channel dropdown with fancy font
# =====================================================

@tree.command(name="moveall", description="Move all members from your VC to selected VC")
@app_commands.describe(channel="Select where to move")
@app_commands.choices(channel=[
    app_commands.Choice(name="ʚ . lounge ¹ ᵛᶜ . 🛋", value="1577694526385029273"),
    app_commands.Choice(name="ʚ . lounge ² ᵛᶜ . 🛋", value="1577694608559706304"),
    app_commands.Choice(name="ʚ . lounge ³ ᵛᶜ . 🛋", value="1577694977549533314"),
    app_commands.Choice(name="ʚ . lounge ⁴ ᵛᶜ . 🛋", value="1577695121695318046"),
    app_commands.Choice(name="ʚ . hangout ᵛᶜ . 🎧", value="1577750394942128211"),
    app_commands.Choice(name="ʚ . euphoria・melancholy ᵛᶜ . 🥀", value="1577970711241293925"),
    app_commands.Choice(name="ʚ . artist ᵛᶜ . 🎙", value="1579434695630913576"),
    app_commands.Choice(name="ʚ . the stage . 🔴", value="1578291284332777634"),
    app_commands.Choice(name="ʚ . roblox ᵛᶜ . 🧱", value="1581051434529464360"),
    app_commands.Choice(name="ʚ . among us ᵛᶜ . 👽", value="1581051519095013446"),
    app_commands.Choice(name="ʚ . 【entity-free fire¦canonical_name=Free Fire】 ᵛᶜ . 🔥", value="1581051613731102720"),
    app_commands.Choice(name="ʚ . 【entity-minecraft¦canonical_name=Minecraft】 ᵛᶜ . ⛏", value="1581051723814801590"),
    app_commands.Choice(name="ʚ . 【entity-valorant¦canonical_name=Valorant】 ᵛᶜ . 🎯", value="1581051824570503329"),
    app_commands.Choice(name="ʚ . gta v ᵛᶜ . 🚙", value="1581236592620732456"),
    app_commands.Choice(name="ʚ . 【entity-codm¦canonical_name=CODM】 ᵛᶜ . 💥", value="1581236859433001030"),
    app_commands.Choice(name="ʚ . 【entity-fortnite¦canonical_name=Fortnite】 ᵛᶜ . 🌀", value="1581237256683782155"),
])
async def moveall(interaction: 【entity-discord¦canonical_name=discord】.Interaction, channel: str):
    if not interaction.user.voice or not interaction.user.voice.channel:
        await interaction.response.send_message("Join a VC first, then use `/moveall`!", ephemeral=True)
        return

    target = interaction.guild.get_channel(int(channel))
    if target is None:
        await interaction.response.send_message("Channel not found!", ephemeral=True)
        return

    my_channel = interaction.user.voice.channel

    if my_channel.id == target.id:
        await interaction.response.send_message("You are already in this VC!", ephemeral=True)
        return

    if len(my_channel.members) == 0:
        await interaction.response.send_message(f"No one is in **{my_channel.name}**!", ephemeral=True)
        return

    count = 0
    for member in list(my_channel.members):
        try:
            await member.move_to(target)
            count += 1
        except:
            pass

    await interaction.response.send_message(f"✦ Moved {count} members from **{my_channel.name}** to **{target.name}**!")

# =====================================================
#  8. .m @user
# =====================================================

@bot.command(name="m")
@commands.has_permissions(move_members=True)
async def move_user(ctx, member: 【entity-discord¦canonical_name=discord】.Member):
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

# =====================================================
#  9. RUN
# =====================================================

bot.run(TOKEN)
