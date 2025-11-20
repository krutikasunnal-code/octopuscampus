from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)  # plaintext for prototype; hash in prod
    full_name = db.Column(db.String(120))
    role = db.Column(db.String(20), default='student')  # student/faculty/admin

class Notification(db.Model):
    __tablename__ = "notifications"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    target = db.Column(db.String(50), default="all")  # all / students / faculty

class Academic(db.Model):
    __tablename__ = "academics"
    id = db.Column(db.Integer, primary_key=True)
    course = db.Column(db.String(120))
    timetable = db.Column(db.String(300))   # simple text
    assignments = db.Column(db.String(500))

class HostelComplaint(db.Model):
    __tablename__ = "hostel_complaints"
    id = db.Column(db.Integer, primary_key=True)
    student = db.Column(db.String(120))
    room_no = db.Column(db.String(20))
    issue = db.Column(db.String(300))
    status = db.Column(db.String(30), default="open")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Book(db.Model):
    __tablename__ = "books"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    author = db.Column(db.String(120))
    available = db.Column(db.Boolean, default=True)

class CafeteriaMenu(db.Model):
    __tablename__ = "cafeteria_menus"
    id = db.Column(db.Integer, primary_key=True)
    day = db.Column(db.String(20))
    menu = db.Column(db.String(500))

class TransportSchedule(db.Model):
    __tablename__ = "transport_schedules"
    id = db.Column(db.Integer, primary_key=True)
    route = db.Column(db.String(200))
    time = db.Column(db.String(50))
    status = db.Column(db.String(50), default="On Time")

class Event(db.Model):
    __tablename__ = "events"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    description = db.Column(db.String(500))
    date = db.Column(db.String(50))
    location = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)