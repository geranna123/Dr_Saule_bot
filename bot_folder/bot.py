import asyncio
import logging
from aiogram import Bot, Dispatcher, F, types
from aiogram.types import Message
from aiogram.fsm.storage.memory import MemoryStorage

import config
from keyboards import main_menu

# 🧾 Настройка логирования
logging.basicConfig(
    filename='bot.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logging.info("🚀 Бот запускается")

# 🤖 Инициализация бота и диспетчера
bot = Bot(token=config.TOKEN)
dp = Dispatcher(storage=MemoryStorage())

# 📍 Старт — главное меню
@dp.message(F.text == "/start")
async def start_handler(message: Message):
    logging.info(f"/start от @{message.from_user.username}")
    await message.answer(
        "👩‍⚕️ Добро пожаловать в Dr_Saule_Bot!\nОставьте заявку, и врач ответит.",
        reply_markup=main_menu
    )

# 💬 Приём текстовых сообщений пациента
@dp.message(F.text)
async def forward_to_doctor(message: Message):
    text = message.text[:config.MAX_MESSAGE_LENGTH]
    logging.info(f"Текст от @{message.from_user.username}: {text}")

    await bot.send_message(
        config.DOCTOR_CHAT_ID,
        f"📩 Новая заявка:\n\n{text}\n\n👤 Пациент: @{message.from_user.username}"
    )

    await message.answer("✅ Заявка отправлена врачу. Ожидайте ответ.")

# 📎 Приём файлов
@dp.message(F.document)
async def forward_file(message: Message):
    doc = message.document.file_id
    file_name = message.document.file_name
    logging.info(f"Файл от @{message.from_user.username}: {file_name}")

    await bot.send_document(
        config.DOCTOR_CHAT_ID,
        document=doc,
        caption=f"📎 Документ от @{message.from_user.username}"
    )

    await message.answer("✅ Файл отправлен врачу.")

# 🚀 Запуск polling
async def main():
    logging.info("📡 Запуск polling...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())