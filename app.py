from __future__ import annotations

from flask import Flask

from extensions import db
from routes import api_bp


def create_app() -> Flask:
    """Фабрика приложения: собирает конфиг, подключает БД и регистрирует маршруты."""
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    app.register_blueprint(api_bp)

    # Создаём таблицы один раз при старте приложения
    with app.app_context():
        db.create_all()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
