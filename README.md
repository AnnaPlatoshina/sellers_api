# 🛍️ Sellers API

Простое и понятное API для управления продавцами, созданное на FastAPI. Идеально для начинающих разработчиков.

## 🚀 Возможности

- ✅ Получение списка всех продавцов
- ✅ Получение данных одного продавца  
- ✅ Обновление данных продавца
- ✅ Создание новых продавцов
- 📚 Автоматическая документация Swagger
- 💾 SQLite база данных

## 🛠️ Технологии

- **FastAPI** - современный фреймворк для API
- **SQLAlchemy** - ORM для работы с базой данных
- **SQLite** - легкая база данных
- **Pydantic** - валидация данных
- **Uvicorn** - ASGI сервер

## 📦 Установка

1. Клонируйте репозиторий:
```bash
git clone <your-repo-url>
cd sellers_api
Создайте виртуальное окружение:

bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# или
.venv\Scripts\activate     # Windows
Установите зависимости:

bash
pip install fastapi uvicorn sqlalchemy databases
🏃 Запуск проекта
bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
После запуска откройте в браузере:

📚 Документация: http://127.0.0.1:8000/docs

🎨 Альтернативная документация: http://127.0.0.1:8000/redoc

📋 API Endpoints
🔹 Получить всех продавцов
GET /sellers

bash
curl -X GET "http://127.0.0.1:8000/sellers"
🔹 Получить одного продавца
GET /sellers/{id}

bash
curl -X GET "http://127.0.0.1:8000/sellers/1"
🔹 Обновить продавца
PUT /sellers/{id}/update

bash
curl -X PUT "http://127.0.0.1:8000/sellers/1/update" \
-H "Content-Type: application/json" \
-d '{"phone": "+79160000000", "city": "Санкт-Петербург"}'
🔹 Создать продавца
POST /sellers/

bash
curl -X POST "http://127.0.0.1:8000/sellers/" \
-H "Content-Type: application/json" \
-d '{
  "name": "Иван Иванов",
  "email": "ivan@mail.com",
  "phone": "+79161234567",
  "city": "Москва"
}'
🎯 Как тестировать
Через документацию (рекомендуется)
Перейдите на http://127.0.0.1:8000/docs

Нажмите на нужный метод

Нажмите "Try it out"

Заполните параметры

Нажмите "Execute"

Через curl команды
Используйте команды из раздела "API Endpoints"

Через тестовый скрипт
bash
python test_api.py
🗃️ Структура проекта
text
sellers_api/
├── main.py          # Основное приложение FastAPI
├── database.py      # Настройка базы данных
├── models.py        # Модели SQLAlchemy
├── schemas.py       # Pydantic схемы
├── test_api.py      # Тестовый скрипт
├── README.md        # Этот файл
└── requirements.txt # Зависимости
📊 Модель данных
python
class Seller:
    id: int      # Уникальный идентификатор
    name: str    # Имя продавца
    email: str   # Email (уникальный)
    phone: str   # Телефон
    city: str    # Город
🐛 Решение проблем
Ошибка: "sqlite3 not found"
bash
# SQLite уже встроен в Python, не устанавливайте его
pip install fastapi uvicorn sqlalchemy databases
Ошибка: "orm_mode is deprecated"
Замените в schemas.py:

python
# Было:
orm_mode = True

# Стало:
from_attributes = True
Не запускается сервер
Проверьте установку зависимостей:

bash
pip list
# Должны быть: fastapi, uvicorn, sqlalchemy, databases
📝 Примеры запросов
Создание продавца
json
{
  "name": "Мария Петрова",
  "email": "maria@example.com",
  "phone": "+79169876543",
  "city": "Санкт-Петербург"
}
Ответ при успехе
json
{
  "id": 1,
  "name": "Мария Петрова",
  "email": "maria@example.com",
  "phone": "+79169876543",
  "city": "Санкт-Петербург"
}
👨‍💻 Разработка
Для дальнейшей разработки можно:

Добавить удаление продавцов

Добавить аутентификацию

Добавить пагинацию

Подключить PostgreSQL

Добавить тесты

📄 Лицензия
MIT License - можно свободно использовать и модифицировать.

⭐ Если проект был полезен, поставьте звездочку на GitHub!

text

## 📌 Как использовать README:

1. Сохраните этот текст в файл `README.md` в корне вашего проекта
2. Обновите информацию под ваши нужды
3. Когда будете заливать на GitHub, этот файл автоматически станет главной страницей репозитория