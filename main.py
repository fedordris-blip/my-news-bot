import os, asyncio, feedparser, google.generativeai as genai
from aiogram import Bot, Dispatcher, types

# Получаем настройки из Koyeb
TOKEN, G_KEY, CHANNEL = os.environ.get('BOT_TOKEN'), os.environ.get('GEMINI_KEY'), os.environ.get('CHANNEL_ID')
genai.configure(api_key=G_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')
bot, dp = Bot(token=TOKEN), Dispatcher()

@dp.message()
async def handle(message: types.Message):
    if message.text == "/check":
        # Логика обхода RSS (упрощенно для запуска)
        await message.answer("🔍 Проверяю источники...")
        # Сюда можно добавить чтение из файла или прямо вписать RSS
    else:
        res = model.generate_content(f"Сделай пост: {message.text}")
        await message.answer(res.text)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
