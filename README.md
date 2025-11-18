## Сервер журнала оценок (Flask + SQLite)

### Что внутри
- `app.py` — Flask-приложение с SQLite (`app.db` создаётся автоматически) и маршрутами:
  - `GET /students`, `POST /students` — справочник учеников
  - `GET /subjects`, `POST /subjects` — справочник предметов
  - `POST /grades` — добавить оценку (`student_id`, `subject_id`, `score`)
  - `GET /grades` — получить оценки, фильтры `?student_id=` и/или `?subject_id=`
  - `PATCH /grades/<id>` — отредактировать оценку
  - `GET /subjects/<subject_id>/average` — средняя оценка по предмету
  - `GET /health` — проверка здоровья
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

# Добавить ученика
curl -X POST http://127.0.0.1:8000/students \
  -H "Content-Type: application/json" \
  -d '{"name": "Иванов"}'

# Добавить предмет
curl -X POST http://127.0.0.1:8000/subjects \
  -H "Content-Type: application/json" \
  -d '{"name": "Математика"}'

# Добавить оценку
curl -X POST http://127.0.0.1:8000/grades \
  -H "Content-Type: application/json" \
  -d '{"student_id": 1, "subject_id": 1, "score": 5}'

# Получить все оценки
curl "http://127.0.0.1:8000/grades"

# Фильтрация по предмету
curl "http://127.0.0.1:8000/grades?subject_id=1"

# Обновить оценку (пример изменяем id=1)
curl -X PATCH http://127.0.0.1:8000/grades/1 \
  -H "Content-Type: application/json" \
  -d '{"score": 4, "subject_id": 1}'

# Средняя оценка по предмету
curl "http://127.0.0.1:8000/subjects/1/average"
```
