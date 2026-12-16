import 【entity-discord¦canonical_name=discord】
from 【entity-discord¦canonical_name=discord】.ext import commands
import os, random

intents = 【entity-discord¦canonical_name=discord】.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# VELORA COLORS
CHARCOAL = 0x2B2B2B
LAVENDER = 0xBBA6E8
ROSE = 0xD990A8
BEIGE = 0xE8DCC8
WHITE = 0xFFF9F5

# MEMORY - simple in-memory
profiles = {}
diaries = {}
collections = {}
rooms = {}

def embed(title, desc, color=LAVENDER):
    e = discord.Embed(title=title, description=desc, color=color)
    e.set_footer(text="VELORA • A little universe, entirely yours")
    return e

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    print("VELORA is ready")
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} commands")
    except Exception as e:
        print(e)

# ---------- BASIC ----------
@bot.tree.command(name="start", description="Start your VELORA journey")
async def start(interaction: discord.Interaction):
    e = embed("✦ Welcome to VELORA ✦",
        "A little universe, entirely yours.\n\n"
        "• `/profile` - tujha VELORA profile\n"
        "• `/vibe` - aajcha vibe check\n"
        "• `/moodboard` - tujha moodboard banav\n"
        "• `/room` - tujhi dream room\n"
        "• `/magazine` - VELORA magazine\n"
        "• `/diary` - secret diary\n"
        "• `/museum` - memories museum\n"
        "• `/collection` - tujhe collections\n"
        "• `/aura` - tujha aura color\n"
        "• `/affirmation` - aajche affirmation",
        LAVENDER)
    await interaction.response.send_message(embed=e)

@bot.tree.command(name="help", description="All VELORA commands")
async def help_cmd(interaction: 【entity-discord¦canonical_name=discord】.Interaction):
    e = embed("VELORA • Commands",
        "`/start` `/help` `/ping`\n"
        "`/profile` `/vibe` `/aura` `/affirmation`\n"
        "`/moodboard` `/room` `/magazine`\n"
        "`/diary` `/museum` `/collection`",
        BEIGE)
    await interaction.response.send_message(embed=e)

@bot.tree.command(name="ping", description="Check if VELORA is awake")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(embed=embed("VELORA is awake ♡", f"Ping: `{round(bot.latency*1000)}ms`", ROSE))

@bot.tree.command(name="vibe", description="Today's vibe check")
async def vibe(interaction: 【entity-discord¦canonical_name=discord】.Interaction):
    vibes = [
        ("Soft Girl Era 🌸", "slow music, chai, no rush today.", LAVENDER),
        ("Main Character Energy ✨", "aaj sagle laksh tujhyavar ahe.", ROSE),
        ("Cozy Cloud ☁️", "blanket, movie, ani shantata.", BEIGE),
        ("Golden Hour Glow 🌇", "tu aaj ekdam chamaktes.", 0xEAB69D),
        ("Chaos but Cute 💅", "thoda gondhal, pan full cute.", CHARCOAL),
    ]
    t, d, c = random.choice(vibes)
    await interaction.response.send_message(embed=embed(t, d, c))

# ---------- PROFILE ----------
@bot.tree.command(name="profile", description="Create / see your VELORA profile")
@discord.app_commands.describe(name="tujha nav", vibe_text="tujha vibe ek oolit", color="favorite color")
async def profile(interaction: discord.Interaction, name: str = None, vibe_text: str = None, color: str = None):
    uid = interaction.user.id
    if name:
        profiles[uid] = {"name": name, "vibe": vibe_text or "soft + dreamy", "color": color or "lavender"}
        e = embed(f"✦ {name} • VELORA Profile ✦", f"**Vibe:** {profiles[uid]['vibe']}\n**Fav Color:** {profiles[uid]['color']}\n**Member:** {interaction.user.mention}", LAVENDER)
        e.set_thumbnail(url=interaction.user.display_avatar.url)
    else:
        p = profiles.get(uid)
        if not p:
            await interaction.response.send_message(embed=embed("Profile nahi sapadla", "Pehle `/profile name: TujhaNav` ne banav.", ROSE), ephemeral=True)
            return
        e = embed(f"✦ {p['name']} • VELORA Profile ✦", f"**Vibe:** {p['vibe']}\n**Fav Color:** {p['color']}", LAVENDER)
        e.set_thumbnail(url=interaction.user.display_avatar.url)
    await interaction.response.send_message(embed=e)

@bot.tree.command(name="aura", description="Find your aura color")
async def aura(interaction: 【entity-discord¦canonical_name=discord】.Interaction):
    auras = [
        ("Lavender Aura 💜", "calm, dreamy, soft-hearted.", LAVENDER),
        ("Rose Aura 🌹", "loving, warm, full of feelings.", ROSE),
        ("Golden Aura ✨", "confident, shining, main character.", 0xEAB69D),
        ("Beige Aura 🤍", "peaceful, aesthetic, grounded.", BEIGE),
    ]
    t, d, c = random.choice(auras)
    await interaction.response.send_message(embed=embed(t, d, c))

@bot.tree.command(name="affirmation", description="Today's affirmation for you")
async def affirmation(interaction: discord.Interaction):
    affs = [
        "Mi enough ahe, jasa ahe tasa.",
        "Maza universe mala sambhaltay.",
        "Aaj mi shant, soft ani strong ahe.",
        "Mazi energy khup sundar ahe.",
        "Mi majhya swapnanchya javal jatoy.",
    ]
    await interaction.response.send_message(embed=embed("♡ Today's Affirmation ♡", random.choice(affs), WHITE))

# ---------- MOODBOARD ----------
@bot.tree.command(name="moodboard", description="Make your moodboard")
@discord.app_commands.describe(mood="mood sang - soft, dreamy, dark, golden")
async def moodboard(interaction: discord.Interaction, mood: str):
    boards = {
        "soft": ("Soft Moodboard 🌸", "lavender + beige + chai + slow songs + cozy blanket", LAVENDER),
        "dreamy": ("Dreamy Moodboard ☁️", "clouds + stars + late night talks + soft light", BEIGE),
        "dark": ("Dark Moodboard 🌙", "charcoal + midnight + rain + deep talks", CHARCOAL),
        "golden": ("Golden Moodboard ✨", "sunset + gold + warm light + main character", 0xEAB69D),
    }
    t, d, c = boards.get(mood.lower(), ("Your Moodboard ✦", f"{mood} vibe - soft, aesthetic, entirely yours.", LAVENDER))
    rooms[interaction.user.id] = t
    await interaction.response.send_message(embed=embed(t, d, c))

# ---------- ROOM ----------
@bot.tree.command(name="room", description="Your dream VELORA room")
@discord.app_commands.describe(style="room style - cozy, luxury, minimal")
async def room(interaction: discord.Interaction, style: str = "cozy"):
    styles = {
        "cozy": "warm lights + soft bed + books + chai corner + fairy lights",
        "luxury": "white + gold + soft velvet + mirror + premium vibes",
        "minimal": "white + beige + clean desk + plants + calm",
    }
    d = styles.get(style.lower(), "soft + aesthetic + entirely yours")
    await interaction.response.send_message(embed=embed(f"✦ Your {style.title()} Room ✦", d, BEIGE))

# ---------- MAGAZINE ----------
@bot.tree.command(name="magazine", description="VELORA Magazine - today's edition")
async def magazine(interaction: 【entity-discord¦canonical_name=discord】.Interaction):
    e = embed("VELORA MAGAZINE • Today's Edition 📰",
        "**Cover Story:** Soft Era is here to stay.\n\n"
        "**Page 2:** 5 cozy things to do tonight\n"
        "**Page 3:** Vibe of the day - slow, soft, golden\n"
        "**Page 4:** Quote - *'Tu jasa ahes, tasach sundar ahes.'*\n\n"
        "Next edition udya. Stay soft.",
        ROSE)
    await interaction.response.send_message(embed=e)

# ---------- DIARY ----------
@bot.tree.command(name="diary", description="Write a secret diary entry")
@discord.app_commands.describe(text="kahi lih - fakt tula disel")
async def diary(interaction: discord.Interaction, text: str):
    diaries.setdefault(interaction.user.id, []).append(text)
    await interaction.response.send_message(embed=embed("♡ Diary Saved ♡", "Tujhi entry safe ahe. Koni vachnar nahi.", LAVENDER), ephemeral=True)

@bot.tree.command(name="museum", description="Your memories museum")
async def museum(interaction: discord.Interaction):
    count = len(diaries.get(interaction.user.id, []))
    e = embed("🏛️ VELORA Museum",
        f"Tujhya memories: **{count}** entries\n\n"
        "Pratyek memory ek chota tara ahe.\n"
        "Tujha museum halo halo motha hotoy.",
        BEIGE)
    await interaction.response.send_message(embed=e, ephemeral=True)

# ---------- COLLECTION ----------
@bot.tree.command(name="collection", description="Add to your collection")
@【entity-discord¦canonical_name=discord】.app_commands.describe(item="kay collect karaychay - song, quote, memory")
async def collection(interaction: discord.Interaction, item: str):
    collections.setdefault(interaction.user.id, []).append(item)
    lst = collections[interaction.user.id]
    txt = "\n".join([f"• {x}" for x in lst[-10:]])
    await interaction.response.send_message(embed=embed("✦ Your Collection ✦", txt, LAVENDER))

bot.run(os.getenv("TOKEN"))
