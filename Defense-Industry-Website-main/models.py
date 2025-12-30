from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()

def get_search_field(context):
    return context.get_current_parameters()['name'].lower() + "|" + context.get_current_parameters()['username'].lower()

class Admin(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    name = db.Column(db.String(100))
    email = db.Column(db.String(120), unique=True)
    is_superadmin = db.Column(db.Boolean, default=False)  # ← нове поле
    search_fields = db.Column(db.String(120), default=get_search_field)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    desc = db.Column(db.Text)
    img = db.Column(db.String(200))

class CarouselItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    img = db.Column(db.String(200))
    title = db.Column(db.String(100))
    desc = db.Column(db.Text)
    text_position = db.Column(db.String(20), default="center")
    button_text = db.Column(db.String(50), default="")
    button_link = db.Column(db.String(200), default="#")
