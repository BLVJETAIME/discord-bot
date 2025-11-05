import discord
from discord.ext import commands
from dotenv import load_dotenv
import os

# Charger le fichier .env
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# Intents pour lire les DMs et messages
intents = discord.Intents.default()
intents.message_content = True
intents.dm_messages = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)

# 🔒 Liste blanche des salons autorisés (nom ou ID)
# Tu peux mettre les noms ou les IDs des salons
ALLOWED_CHANNELS = [
    1428355155883065435,
    1428355191715139634,
    1428355191715139634,
    1428589361154228308,
    "logiciels",
    "jeux",
    "films",
    "drive-cours",
    "texte-article-débat"




]

@bot.event
async def on_ready():
    print(f"✅ {bot.user} est connecté et prêt !")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    # Si le message vient d’un DM
    if isinstance(message.channel, discord.DMChannel):
        try:
            salon_nom, contenu = message.content.split(":", 1)
        except ValueError:
            await message.author.send(
                "⚠️ Format invalide. Utilise : `nom_du_salon: ton message`"
            )
            return

        salon_nom = salon_nom.strip()
        contenu = contenu.strip()

        # Chercher le salon dans tous les serveurs
        target_channel = None
        for guild in bot.guilds:
            # Recherche par nom
            channel = discord.utils.get(guild.text_channels, name=salon_nom)
            # Recherche par ID si c'est un entier
            if not channel and salon_nom.isdigit():
                channel = discord.utils.get(guild.text_channels, id=int(salon_nom))
            if channel:
                target_channel = channel
                break

        if target_channel:
            # Vérifier si le salon est dans la liste blanche
            if target_channel.name in ALLOWED_CHANNELS or target_channel.id in ALLOWED_CHANNELS:
                await target_channel.send(f" {contenu}")
                await message.author.send(f"✅ Message envoyé dans #{target_channel.name}")
            else:
                await message.author.send(f"⚠️ Salon '{target_channel.name}' non autorisé.")
        else:
            await message.author.send(f"⚠️ Salon '{salon_nom}' introuvable.")

    await bot.process_commands(message)

bot.run(TOKEN)
