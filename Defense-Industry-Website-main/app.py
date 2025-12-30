from flask import Flask
from flask_login import LoginManager
from werkzeug.security import generate_password_hash
from models import db, Admin
from blueprints.public import public_bp
from blueprints.admin import admin_bp
from blueprints.auth import auth_bp

def create_app():
    app = Flask(__name__)
    app.secret_key = "SayGex"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
    app.config["SQLALCHEMY_ECHO"] = False
    app.config["UPLOAD_FOLDER"] = "static/img"

    # ---------- INIT DB ----------
    db.init_app(app)

    # ---------- LOGIN MANAGER ----------
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    @login_manager.user_loader
    def load_user(user_id):
        return Admin.query.get(int(user_id))

    # ---------- REGISTER BLUEPRINTS ----------
    app.register_blueprint(public_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(auth_bp)

    # ---------- CREATE DB & FIRST ADMIN ----------
    with app.app_context():
        db.create_all()
        if not Admin.query.first():
            admin = Admin(
                username="admin",
                password=generate_password_hash("12345"),
                name="Головний Адмін",
                email="admin@example.com",
                is_superadmin=True
            )
            db.session.add(admin)
            db.session.commit()

    return app
