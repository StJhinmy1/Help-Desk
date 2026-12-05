from . import db
from flask_login import UserMixin
from sqlalchemy.sql import func

class Ticket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    problem = db.Column(db.String(50))
    department = db.Column(db.String(50))
    data = db.Column(db.String(10000))
    date = db.Column(db.DateTime(timezone=True), default=func.now())
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    attachment = db.Column(db.String(255), nullable=True)

    status = db.Column(db.String(30), default="Aberto")
    response = db.Column(db.String(10000), default="")
    handled_by = db.Column(db.String(150), default="")

    responses = db.relationship(
        "TicketResponse",
        backref="ticket",
        order_by="TicketResponse.date.asc()",
        cascade="all, delete-orphan"
    )

class TicketResponse(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    message = db.Column(db.String(10000), nullable=False)
    date = db.Column(db.DateTime(timezone=True), default=func.now())
    ticket_id = db.Column(db.Integer, db.ForeignKey("ticket.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    author = db.relationship("User")

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(30), unique=True)
    password = db.Column(db.String(150))
    first_name= db.Column(db.String(150))
    admin = db.Column(db.Boolean, default=False)
    tickets = db.relationship("Ticket", backref="author")


