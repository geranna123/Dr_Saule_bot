from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [KeyboardButton("💬 Чат"), KeyboardButton("🔊 Звук")],
        [KeyboardButton("🔗 Ссылка"), KeyboardButton("🛑 Стоп")],
        [KeyboardButton("📎 Прикрепить файл"), KeyboardButton("ℹ️ О себе")],
        [KeyboardButton("❌ Отмена")]
    ],
)
