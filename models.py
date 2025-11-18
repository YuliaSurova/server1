from __future__ import annotations

from extensions import db


class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)

    def to_dict(self) -> dict[str, int | str]:
        return {"id": self.id, "name": self.name}


class Subject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)

    def to_dict(self) -> dict[str, int | str]:
        return {"id": self.id, "name": self.name}


class Grade(db.Model):
    # Оценка хранит ссылки на ученика и предмет по их id
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("student.id"), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey("subject.id"), nullable=False)
    score = db.Column(db.Float, nullable=False)
    student = db.relationship("Student")
    subject = db.relationship("Subject")

    def to_dict(self) -> dict[str, str | int | float | None]:
        # Возвращаем и id, и читаемые имена для удобства клиента
        return {
            "id": self.id,
            "student_id": self.student_id,
            "student": self.student.name if self.student else None,
            "subject_id": self.subject_id,
            "subject": self.subject.name if self.subject else None,
            "score": self.score,
        }
