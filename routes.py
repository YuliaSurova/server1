from flask import Blueprint, jsonify, request
from sqlalchemy.exc import SQLAlchemyError

from extensions import db
from models import Grade, Student, Subject

# Все роуты собираем в один blueprint, чтобы легко подключать к приложению
api_bp = Blueprint("api", __name__)


@api_bp.get("/students")
def list_students():
    students = Student.query.order_by(Student.name.asc()).all()
    return jsonify([student.to_dict() for student in students])


@api_bp.post("/students")
def add_student():
    payload = request.get_json(silent=True) or {}
    name = payload.get("name")

    if not name:
        return jsonify({"error": "name is required"}), 400

    if Student.query.filter_by(name=name).first():
        return jsonify({"error": "student already exists"}), 409

    student = Student(name=name)
    db.session.add(student)
    try:
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"error": "failed to save student"}), 500

    return jsonify(student.to_dict()), 201


@api_bp.get("/subjects")
def list_subjects():
    subjects = Subject.query.order_by(Subject.name.asc()).all()
    return jsonify([subject.to_dict() for subject in subjects])


@api_bp.post("/subjects")
def add_subject():
    payload = request.get_json(silent=True) or {}
    name = payload.get("name")

    if not name:
        return jsonify({"error": "name is required"}), 400

    if Subject.query.filter_by(name=name).first():
        return jsonify({"error": "subject already exists"}), 409

    subject = Subject(name=name)
    db.session.add(subject)
    try:
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"error": "failed to save subject"}), 500

    return jsonify(subject.to_dict()), 201


@api_bp.post("/grades")
def add_grade():
    payload = request.get_json(silent=True) or {}
    student_id = payload.get("student_id")
    subject_id = payload.get("subject_id")
    score = payload.get("score")

    if not all([student_id, subject_id]) or score is None:
        return jsonify({"error": "student_id, subject_id and score are required"}), 400

    # Проверяем, что связанные записи существуют
    student = Student.query.get(student_id)
    subject = Subject.query.get(subject_id)
    if not student or not subject:
        return jsonify({"error": "student_id or subject_id not found"}), 404

    try:
        score_value = float(score)
    except (TypeError, ValueError):
        return jsonify({"error": "score must be a number"}), 400

    grade = Grade(student_id=student.id, subject_id=subject.id, score=score_value)
    db.session.add(grade)
    try:
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"error": "failed to save grade"}), 500

    return jsonify(grade.to_dict()), 201


@api_bp.get("/grades")
def list_grades():
    student_id = request.args.get("student_id", type=int)
    subject_id = request.args.get("subject_id", type=int)

    query = Grade.query
    if student_id is not None:
        query = query.filter(Grade.student_id == student_id)
    if subject_id is not None:
        query = query.filter(Grade.subject_id == subject_id)

    grades = query.order_by(Grade.id.asc()).all()
    return jsonify([grade.to_dict() for grade in grades])


@api_bp.patch("/grades/<int:grade_id>")
def update_grade(grade_id: int):
    grade = Grade.query.get_or_404(grade_id)
    payload = request.get_json(silent=True) or {}

    if "student_id" in payload:
        student = Student.query.get(payload["student_id"])
        if not student:
            return jsonify({"error": "student_id not found"}), 404
        grade.student_id = student.id
    if "subject_id" in payload:
        subject = Subject.query.get(payload["subject_id"])
        if not subject:
            return jsonify({"error": "subject_id not found"}), 404
        grade.subject_id = subject.id
    if "score" in payload:
        try:
            grade.score = float(payload["score"])
        except (TypeError, ValueError):
            return jsonify({"error": "score must be a number"}), 400

    try:
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"error": "failed to update grade"}), 500

    return jsonify(grade.to_dict())


@api_bp.get("/subjects/<int:subject_id>/average")
def subject_average(subject_id: int):
    subject = Subject.query.get_or_404(subject_id)
    records = Grade.query.filter(Grade.subject_id == subject_id).all()
    if not records:
        return jsonify(
            {"subject_id": subject.id, "subject": subject.name, "average": None, "count": 0}
        )

    avg_score = sum(g.score for g in records) / len(records)
    return jsonify(
        {
            "subject_id": subject.id,
            "subject": subject.name,
            "average": avg_score,
            "count": len(records),
        }
    )


@api_bp.get("/health")
def health():
    return jsonify({"status": "ok"})
