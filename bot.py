import discord
from discord.ext import commands

# Configuração dos intents
intents = discord.Intents.default()
intents.members = True  # necessário para detectar entrada/saída/ban

bot = commands.Bot(command_prefix="!", intents=intents)

# ID do canal onde o bot vai mandar as mensagens
CANAL_ID = 1453165325565563024  # TROQUE pelo ID do seu canal

@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')

# Quando um membro entra no servidor
@bot.event
async def on_member_join(member):
    canal = bot.get_channel(CANAL_ID)
    if canal:
        await canal.send(f'👋 **{member.name}** entrou no servidor!')

# Quando um membro sai ou é kickado
@bot.event
async def on_member_remove(member):
    canal = bot.get_channel(CANAL_ID)
    if canal:
        await canal.send(f'🚪 **{member.name}** saiu do servidor.')

# Quando um membro é banido
@bot.event
async def on_member_ban(guild, user):
    canal = bot.get_channel(CANAL_ID)
    if canal:
        await canal.send(f'🔨 **{user.name}** foi banido do servidor.')

# Inicia o bot
bot.run("MTQ1MzE2NTMyNTU2NTU2MzAyNA.G8TQ4Z.rv47dE1a4BKjnRF1JHTyEkCcCbhS0T2vuMDcms")

python bot.py
