import random
import requests
import os
import discord
from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)
@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')
@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')
@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)
@bot.command()
async def mem(ctx):

    img_name = random.choice(os.listdir("images"))
    with open(f"images/{img_name}", 'rb') as f:
        picture = discord.File(f)
        await ctx.send(file=picture)
def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command('duck')
async def duck(ctx):
    '''duck komutunu çağırdığımızda, program ordek_resmi_urlsi_al fonksiyonunu çağırır.'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

gorevler = [
    "Bugün plastik kullanmamaya çalış.",
    "Bugün gereksiz yanan bir ışığı kapat.",
    "Bugün bir çöpü yerden alıp çöpe at.",
    "Bugün suyu boşa akıtmamaya dikkat et.",
    "Bugün geri dönüşüm kutusuna bir şey at."
]

@bot.command()
async def gorev(ctx):
    gorev = random.choice(gorevler)
    await ctx.send(f"Günlük Doğa Görevi: {gorev}")    

bot.run("buraya token gelicek")
