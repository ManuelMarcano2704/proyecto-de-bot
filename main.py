import discord
import random
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)

TOKEN = "MTQxMTIxMDU5NjkxMjg2MTIxNA.GmaZJ9.Eg7NffkRpb3K6fWlHifkRC_-X0F8N3o-f2YU94"  

@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')

@bot.command() 
async def hola(ctx): 
    await ctx.send(f'Hola {ctx.author.name} ¿Cómo estas?') 

@bot.command() 
async def bien(ctx): 
    await ctx.send(f'Perfecto {ctx.author.name}, juguemos un juego') 

@bot.command() 
async def mal(ctx): 
    await ctx.send(f'O que mal {ctx.author.name}, ¿quisieras jugar un juego para alegrarte?')

@bot.command()
async def si(ctx):
    await ctx.send(f'Bueno {ctx.author.name}, vamos a jugar a cara o sello. Escribe /cara o /sello.')

@bot.command()
async def cara(ctx):
    resultado = random.choice(["cara", "sello"])  # tiramos la moneda
    if resultado == "cara":
        await ctx.send(f'{ctx.author.name}, salió **cara**. ¡Bien, has ganado! 🎉oye mira un secreto pon /meme')
    else:
        await ctx.send(f'{ctx.author.name}, salió **sello**. Oh, has perdido 😢oye mira un secreto pon /meme')

@bot.command()
async def sello(ctx):
    resultado = random.choice(["cara", "sello"])  # tiramos la moneda
    if resultado == "sello":
        await ctx.send(f'{ctx.author.name}, salió **sello**. ¡Bien, has ganado! oye mira un secreto pon /meme 🎉')
    else:
        await ctx.send(f'{ctx.author.name}, salió **cara**. Oh, has perdido 😢oye mira un secreto pon /meme')

@bot.command()
async def meme(ctx):
    memes = ["img/meme1.jpeg", "img/meme2.jpeg", "img/meme3.jpeg"]
    elegido = random.choice(memes)
    with open(elegido, "rb") as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

# --- Comando piedra ---
@bot.command()
async def piedra(ctx):
    resultado = random.choice(["piedra", "papel", "tijera"])
    if resultado == "tijera":
        await ctx.send(ctx.author.name + ", salió **tijera**. ¡Bien, ganaste! 🎉 oye mira un secreto pon /meme")
    elif resultado == "papel":
        await ctx.send(ctx.author.name + ", salió **papel**. Oh, perdiste 😢 oye mira un secreto pon /meme")
    else:
        await ctx.send(ctx.author.name + ", salió **piedra**. Es un empate 🤝 oye mira un secreto pon /meme")

# --- Comando papel ---
@bot.command()
async def papel(ctx):
    resultado = random.choice(["piedra", "papel", "tijera"])
    if resultado == "piedra":
        await ctx.send(ctx.author.name + ", salió **piedra**. ¡Bien, ganaste! 🎉 oye mira un secreto pon /meme")
    elif resultado == "tijera":
        await ctx.send(ctx.author.name + ", salió **tijera**. Oh, perdiste 😢 oye mira un secreto pon /meme")
    else:
        await ctx.send(ctx.author.name + ", salió **papel**. Es un empate 🤝 oye mira un secreto pon /meme")

# --- Comando tijera ---
@bot.command()
async def tijera(ctx):
    resultado = random.choice(["piedra", "papel", "tijera"])
    if resultado == "papel":
        await ctx.send(ctx.author.name + ", salió **papel**. ¡Bien, ganaste! 🎉 oye mira un secreto pon /meme")
    elif resultado == "piedra":
        await ctx.send(ctx.author.name + ", salió **piedra**. Oh, perdiste 😢 oye mira un secreto pon /meme")
    else:
        await ctx.send(ctx.author.name + ", salió **tijera**. Es un empate 🤝 oye mira un secreto pon /meme")

bot.run(TOKEN)


