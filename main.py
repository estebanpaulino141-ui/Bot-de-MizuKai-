import discord
from discord.ext import commands
import os

# Configuración del bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print('¡El Asistente de MizuKai está listo y en línea!')

@bot.command()
async def hola(ctx):
    await ctx.send(f"¡Hola {ctx.author.name}! ¿En qué te puedo ayudar hoy?")

@bot.command()
async def juego(ctx, eleccion: str = None):
    import random
    opciones = ['piedra', 'papel', 'tijera']
    if eleccion not in opciones:
        await ctx.send("Por favor, escribe: `!juego piedra`, `!juego papel` o `!juego tijera`.")
        return

    bot_choice = random.choice(opciones)
    await ctx.send(f"Tú elegiste **{eleccion}** y yo elegí **{bot_choice}**.")

    if eleccion == bot_choice:
        await ctx.send("¡Es un empate! 😮")
    elif (eleccion == 'piedra' and bot_choice == 'tijera') or \
         (eleccion == 'papel' and bot_choice == 'piedra') or \
         (eleccion == 'tijera' and bot_choice == 'papel'):
        await ctx.send("¡Ganaste! 🎉")
    else:
        await ctx.send("¡Gané yo! 🤖")

# Render leerá el token desde una variable de entorno.
bot.run(os.getenv('DISCORD_TOKEN'))
