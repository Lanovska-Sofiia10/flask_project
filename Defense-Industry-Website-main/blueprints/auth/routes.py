from flask import render_template, redirect, url_for, flash, session
from flask_login import login_user, logout_user, login_required
from werkzeug.security import check_password_hash

from models import Admin
from forms import LoginForm

from . import auth_bp

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = Admin.query.filter_by(username=form.username.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            session["admin_name"] = user.name
            return redirect(url_for("admin.dashboard"))
        flash("Невірний логін або пароль")
    return render_template("admin.html", form=form)

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    session.pop("admin_name", None)
    return redirect(url_for("auth.login"))
