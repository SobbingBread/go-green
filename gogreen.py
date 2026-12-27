# import discord
# from bot_logic import gen_pass, gen_emodji
# # Variabel intents menyimpan hak istimewa bot
# intents = discord.Intents.default()
# # Mengaktifkan hak istimewa message-reading
# intents.message_content = True
# # Membuat bot di variabel klien dan mentransfernya hak istimewa
# client = discord.Client(intents=intents)

# @client.event
# async def on_ready():
#     print(f'Kita telah masuk sebagai {client.user}')

# @client.event
# async def on_message(message):
#     if message.author == client.user:
#         return
#     if message.content.startswith('$halo'):
#         await message.channel.send("Hi!")
#     elif message.content.startswith('$bye'):
#         await message.channel.send("\U0001f642")
#     elif message.content.startswith('$pass'):
#         await message.channel.send(gen_pass(8))
#     elif message.content.startswith('$emodji'):
#         await message.channel.send(gen_emodji())
#     else:
#         await message.channel.send(message.content)

# client.run()
import requests
import os
import random 
import discord
from discord.ext import commands
from bot_logic import gen_pass, gen_emodji
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def emodji(ctx):
    await ctx.send(gen_emodji())

@bot.command()
async def password(ctx, pass_length:int):
    await ctx.send(gen_pass(pass_length))

@bot.command()
async def roll(ctx, dice: str):
    """Rolls a dice in NdN format."""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Format has to be in NdN!')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)

@bot.command()
async def meme(ctx):
    image_name = random.choice(os.listdir('images'))
    with open(f'images/{image_name}', 'rb') as f:
        # Mari simpan file perpustakaan/library Discord yang dikonversi dalam variabel ini!
        picture = discord.File(f)
   # Kita kemudian dapat mengirim file ini sebagai tolok ukur!
    await ctx.send(file=picture)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    '''Setelah kita memanggil perintah bebek (duck), program akan memanggil fungsi get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command('Tips')
async def Tips(ctx):
    tipslist = [
        'Pelajari tentang daur ulang dan bahan apa saja yang dapat didaur ulang.',
        'Mendaur ulang barang lama daripada membuangnya',
        'Gunakan barang yang dapat digunakan kembali untuk mengurangi penggunaan barang sekali pakai.',
        'Cari tahu produk dan kemasan mana yang terbaik untuk didaur ulang danpilihlah saat Anda membelinya.',
        'Hemat air dengan tidak membiarkan keran air terbuka saat Anda tidak menggunakan air',
        'Gunakan peralatan hemat energi di rumah, seperti bola lampu dan AC.',
        'Beli makanan dari sumber lokal untuk mengurangi biaya transportasi.',
        'Cobalah untuk menggunakan transportasi umum, sepeda, dan berjalan kaki (jika memungkinkan) daripada menggunakan mobil'

    ]
    await ctx.send(random.choice(tipslist))

def get_waste_type(waste):
    #standarisasi inputan
    waste = waste.lower().strip()
    non_recyclable_waste = ["food scraps", "dirty tissue", "diaper", "cigarette butt", "styrofoam"]
    recyclable_waste = ["plastic bottle", "plastic cup", "glass bottle", "newspaper", "cardboard", "can"]

    if waste in recyclable_waste:
        return "Its a recycle able waste"
    elif waste in non_recyclable_waste:
        return "its a non recycle able waste" 
    else:
        return "data not found"

@bot.command('type')
async def waste_type(ctx, *, waste:str):
    type_waste = get_waste_type(waste)

    await ctx.send(type_waste)

bot.run()

