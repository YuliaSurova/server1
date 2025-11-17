## Python HTTP server template

Простой шаблон HTTP сервера на Flask с SQLite. Реализованы один GET и один POST метод, всё готово для локального запуска.

### Что внутри
- `app.py` — Flask-приложение с роутами `GET /items`, `POST /items` и `GET /health`, подключение к SQLite (`app.db` создаётся автоматически).
- `requirements.txt` — зависимости (`Flask`, `Flask-SQLAlchemy`).
- `.gitignore` — базовые исключения для Python и базы.

### Требования
- Python 3.11+.

### Установка и запуск
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Сервер поднимется на `http://127.0.0.1:8000`.

### Примеры запросов
```bash
# Проверка доступности
curl http://127.0.0.1:8000/health

# Получить все элементы (пустой список на старте)
curl http://127.0.0.1:8000/items

# Создать элемент
curl -X POST http://127.0.0.1:8000/items \
  -H "Content-Type: application/json" \
  -d '{"name": "demo"}'

# Проверка что элемент добавился
curl http://127.0.0.1:8000/items
```
