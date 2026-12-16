# =====================================================
#  VELORA - EUPHORIA SOCIETY
#  A little universe, entirely yours.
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

TOKEN = os.getenv(" TOKEN")

intents = discord.Intents.default()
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
#  6. SLASH COMMANDS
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
        "`.mall #channel` - Move all members from that VC to your VC\n"
        "`.mallall` - Move all members from all VCs to your VC"
    )

# =====================================================
#  7. MODERATION - MOVE COMMANDS
# =====================================================

# .m @user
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

@move_user.error
async def move_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("You do not have Move Members permission!")
    elif isinstance(error, commands.MemberNotFound):
        await ctx.send("User not found! Use like this: `.m @user`")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("Use like this: `.m @user`")

# .mall #channel
@bot.command(name="mall")
@commands.has_permissions(move_members=True)
async def move_all(ctx, channel: discord.VoiceChannel = None):
    if not ctx.author.voice or not ctx.author.voice.channel:
        await ctx.send("Join a VC first, then use `.mall`!")
        return
    if channel is None:
        await ctx.send("Use like this: `.mall #channel-name`")
        return
    if len(channel.members) == 0:
        await ctx.send(f"No one is in **{channel.name}**!")
        return
    my_channel = ctx.author.voice.channel
    count = 0
    for member in list(channel.members):
        try:
            await member.move_to(my_channel)
            count += 1
        except:
            pass
    await ctx.send(f"✦ Moved {count} members from **{channel.name}** to **{my_channel.name}**!")

@move_all.error
async def move_all_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("You do not have Move Members permission!")
    elif isinstance(error, commands.ChannelNotFound):
        await ctx.send("Channel not found! Use like this: `.mall #channel-name`")

# .mallall
@bot.command(name="mallall")
@commands.has_permissions(move_members=True)
async def move_all_all(ctx):
    if not ctx.author.voice or not ctx.author.voice.channel:
        await ctx.send("Join a VC first, then use `.mallall`!")
        return
    my_channel = ctx.author.voice.channel
    count = 0
    for channel in ctx.guild.voice_channels:
        if channel.id == my_channel.id:
            continue
        for member in list(channel.members):
            try:
                await member.move_to(my_channel)
                count += 1
            except:
                pass
    await ctx.send(f"✦ Moved {count} members to **{my_channel.name}**!")

@move_all_all.error
async def move_all_all_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("You do not have Move Members permission!")

# =====================================================
#  8. RUN
# =====================================================

bot.run(TOKEN)
