from aiogram import Bot, Dispatcher, types, F
import asyncio

TOKEN = "8437440465:AAEquJ2S9fuLB0fKBnh5k6k9aetSSNnygz0"
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(F.text == '/start')
async def start(message: types.Message):
    await message.answer("Assalamu alaykum, botimizga xush kelibsiz")

@dp.message(F.text == '/help')
async def start(message: types.Message):
    await message.answer("sizga qanday yordam kerak")

@dp.message(F.text == '/bot_haqida')
async def start(message: types.Message):
    await message.answer("Botimizning asosiy vazifasi davlatlar haqida malumot berish")

@dp.message(F.text == '/poytaxtlar')
async def start(message: types.Message):
    await message.answer("davlat nomini kiriting")

@dp.message(F.text == 'Uzbekiston')
async def start(message: types.Message):
    await message.answer("Poytaxti: Toshkent  Axoli_soni: 38 mln  maydoni: 448 mln kv km  prezidenti: Shavkat Mirziyoyev  Mustaqilligi: 1991-yil, 1-sentabr")

@dp.message(F.text == 'Rossiya')
async def start(message: types.Message):
    await message.answer("Poytaxti: Moskiva  Axoli_soni: 146 mln  maydoni: 17 098 246 km²  prezidenti: Vladimir Putin  Mustaqilligi: 1990-yil 12-iyun")


@dp.message(F.text == 'Yaponya')
async def start(message: types.Message):
    await message.answer("Poytaxti: Tokio  Axoli_soni: 125 mln  maydoni: 377 975 km²  prezidenti: Naruhito  Mustaqilligi: 1952-yil 28-aprelda")
  

@dp.message(F.text == 'Janubiy Koreya')
async def start(message: types.Message):
    await message.answer("Poytaxti: Seul  Axoli_soni: 51 mln  maydoni: 100 210 km²  prezidenti: Yoon Suk Yeol  Mustaqilligi: 1945-yil 15-avgust")

@dp.message(F.text == 'Shimoliy Koreya')
async def start(message: types.Message):
    await message.answer("Poytaxti: Pxenyan  Axoli_soni: 26 mln  maydoni: 120 540 km²  prezidenti: Kim Jong Un  Mustaqilligi: 1945-yil")

@dp.message(F.text == 'Xitoy')
async def start(message: types.Message):
    await message.answer("Poytaxti: pekin  Axoli_soni: 1,4 mlrd  maydoni: 9 600 000 km²  prezidenti: Si Tszinpin  Mustaqilligi: 1949-yil 1-oktabr")

@dp.message(F.text == 'AQSH')
async def start(message: types.Message):
    await message.answer("Poytaxti: Vashington  Axoli_soni: 333  maydoni: 9 833 520 km²  prezidenti: Donald J. Trump   Mustaqilligi: 1776-yil 4-iyulda")

@dp.message(F.text == 'Afrika')
async def start(message: types.Message):
    await message.answer("Poytaxti: yuq  Axoli_soni: 1,4 milliar  maydoni: 30 370 000 km²  prezidenti: yuq    Mustaqilligi: 1950 - 1970")

async def main():
    print("Bot is start...")
    await dp.start_polling(bot)

if __name__=='__main__':
    asyncio.run(main())
