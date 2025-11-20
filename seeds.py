from app import app
from models import db, User, Notification, Academic, HostelComplaint, Book, CafeteriaMenu, TransportSchedule, Event
import os

with app.app_context():
    db.create_all()
    # Avoid duplicate seeding
    if not User.query.first():
        u = User(username="student1", password="pass123", full_name="Preethi V N")
        db.session.add(u)
        db.session.add(User(username="admin", password="admin", full_name="Admin", role="admin"))
        # Notifications
        db.session.add(Notification(title="Welcome to Octopus Campus", message="This is a unified campus system."))
        db.session.add(Notification(title="Library timing", message="Library open 9AM-6PM"))
        # Academics
        db.session.add(Academic(course="AI & ML", timetable="Mon: 9-11, Wed: 9-11", assignments="Assignment1: Build model"))
        # Hostel
        db.session.add(HostelComplaint(student="Preethi V N", room_no="B-101", issue="Light not working", status="closed"))
        # Books
        db.session.add(Book(title="Introduction to AI", author="Russell & Norvig", available=True))
        db.session.add(Book(title="Deep Learning", author="Goodfellow", available=False))
        # Cafeteria
        db.session.add(CafeteriaMenu(day="Monday", menu="Idli, Sambar, Juice"))
        db.session.add(CafeteriaMenu(day="Tuesday", menu="Dosa, Chutney, Tea"))
        # Transport
        db.session.add(TransportSchedule(route="Main Gate - City Center", time="7:00 AM", status="On Time"))
        # Events
        db.session.add(Event(title="Tech Fest", description="Annual college tech fest", date="2025-12-10", location="Auditorium"))
        db.session.commit()
    print("DB seeded.")