# 🔍 Получаем текущую папку проекта
$projectPath = Get-Location
Write-Host "📁 Текущая папка: $projectPath"

# ✅ Путь к Python 3.10 — проверь, что он установлен!
$pythonPath = "C:\Users\Anna\AppData\Local\Programs\Python\Python310\python.exe"
if (!(Test-Path $pythonPath)) {
    Write-Host "❌ Python 3.10 не найден по пути $pythonPath"
    exit
}

# 🧹 Удаление старого окружения
if (Test-Path ".venv") {
    Remove-Item -Recurse -Force ".venv"
    Write-Host "🧼 Старое окружение удалено"
}

# 🆕 Создание нового окружения
& $pythonPath -m venv .venv
Write-Host "✅ Новое окружение создано"

# ⚡ Активация окружения
& ".\.venv\Scripts\Activate.ps1"
Write-Host "⚡ Окружение активировано"

# 📦 Установка зависимостей
pip install --upgrade pip
Write-Host "⬆️ pip обновлён"
pip install -r requirements.txt
Write-Host "📦 Зависимости установлены"

# ▶️ Запуск бота
if (!(Test-Path "bot.py")) {
    Write-Host "Файл bot.py не найден!"
    exit
}
Write-Host "Бот запускается..."
python bot.py