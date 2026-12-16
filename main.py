import discord
from discord import app_commands
from discord.ext import commands
import os
import json

TOKEN = os.getenv("TOKEN")
BANNER_URL = "https://media.discordapp.net/attachments/1580476092890882200/1582773460743229512/are-majh-nahi-banner-default-set-like-jevha-profil.webp?ex=6b23f827&is=6b22a6a7&hm=a909ab1d025b7b58b547395bc79fa84b6d6c7e283851c72429f776210a3f6909&format=webp&width=1104&height=621"

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.voice_states = True

bot = commands.Bot(command_prefix=".", intents=intents)
tree = bot.tree

profiles = {}
if os.path.exists("profiles.json"):
    with open("profiles.json") as f:
        profiles = json.load(f)

def save():
    with open("profiles.json", "w") as f:
        json.dump(profiles, f, indent=2)

def make_embed(user, d):
    e = discord.Embed(title="VELORA - " + d["name"].upper(), description="A little universe, entirely yours.", color=0xB9A7E8)
    e.set_thumbnail(url=user.display_avatar.url)
    e.set_image(url=BANNER_URL)
    e.add_field(name="Vibe", value=d["vibe"], inline=False)
    e.add_field(name="Fav Color", value=d["color"], inline=True)
    e.add_field(name="Level", value="Level " + str(d["level"]), inline=True)
    e.add_field(name="XP", value=str(d["xp"]) + " / 1000", inline=False)
    e.set_footer(text="VELORA - EUPHORIA SOCIETY")
    return e

@bot.event
async def on_ready():
    await tree.sync()
    print("VELORA online as " + str(bot.user))

@tree.command(name="start", description="Create your VELORA profile")
@app_commands.describe(name="Your name", vibe="Your vibe", color="Your fav color")
async def start(interaction: discord.Interaction, name: str, vibe: str, color: str):
    profiles[str(interaction.user.id)] = {"name": name, "vibe": vibe, "color": color, "level": 1, "xp": 320}
    save()
    await interaction.response.send_message("Welcome, " + name, embed=make_embed(interaction.user, profiles[str(interaction.user.id)]))

@tree.command(name="profile", description="See your profile")
async def profile(interaction: discord.Interaction):
    uid = str(interaction.user.id)
    if uid not in profiles:
        await interaction.response.send_message("Use /start first!", ephemeral=True)
        return
    await interaction.response.send_message(embed=make_embed(interaction.user, profiles[uid]))

@tree.command(name="ping", description="Check VELORA")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("VELORA is here")

@tree.command(name="moveall", description="Move all from your VC to selected VC")
@app_commands.describe(channel="Select where to move")
async def moveall(interaction: discord.Interaction, channel: discord.VoiceChannel):
    if not interaction.user.voice or not interaction.user.voice.channel:
        await interaction.response.send_message("Join a VC first!", ephemeral=True)
        return
    mine = interaction.user.voice.channel
    if mine.id == channel.id:
        await interaction.response.send_message("Already in this VC!", ephemeral=True)
        return
    count = 0
    for m in list(mine.members):
        try:
            await m.move_to(channel)
            count += 1
        except:
            pass
    await interaction.response.send_message("Moved " + str(count) + " members from " + mine.name + " to " + channel.name + "!")

@bot.command(name="m")
@commands.has_permissions(move_members=True)
async def move_one(ctx, member: discord.Member):
    if not ctx.author.voice or not ctx.author.voice.channel:
        await ctx.send("Join a VC first, then use .m !")
        return
    if not member.voice or not member.voice.channel:
        await ctx.send("That user is not in any VC!")
        return
    try:
        await member.move_to(ctx.author.voice.channel)
        await ctx.send("Moved " + member.mention + " to " + ctx.author.voice.channel.name + "!")
    except:
        await ctx.send("Bot does not have Move Members permission!")

@move_one.error
async def move_one_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("You do not have Move Members permission!")
    elif isinstance(error, commands.MemberNotFound):
        await ctx.send("Use like this: .m @user")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("Use like this: .m @user")

bot.run(TOKEN)
