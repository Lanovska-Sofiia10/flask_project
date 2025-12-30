from flask import render_template, request, redirect, url_for, session, abort
from flask_login import login_required, current_user
from werkzeug.security import generate_password_hash
from werkzeug.utils import secure_filename
from functools import wraps
import os

from models import db, Product, Admin, CarouselItem
from forms import ProductForm, AdminForm, CarouselForm

# Імпортуємо blueprint, створений у __init__.py
from . import admin_bp

# --------- DECORATORS ---------
def superadmin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_superadmin:
            abort(403)
        return f(*args, **kwargs)
    return decorated


# ------- DASHBOARD -------
@admin_bp.route("/dashboard")
@login_required
def dashboard():
    q = request.args.get("q", "").lower()
    products = Product.query.filter(Product.name.ilike(f"%{q}%")).all() if q else Product.query.all()
    return render_template("admin_dashboard.html", products=products, admin_name=session.get("admin_name"))

# ------- ADMINS -------
@admin_bp.route("/admins")
@login_required
@superadmin_required
def admin_list():
    q = request.args.get("q", "").lower()
    admins = Admin.query
    if q:
        admins = admins.filter(Admin.search_fields.like(f"%{q}%"))
    return render_template("admin_dashboard_admins.html", admins=admins, admin_name=session.get("admin_name"))

@admin_bp.route("/add_admin", methods=["GET", "POST"])
@login_required
@superadmin_required
def add_admin():
    form = AdminForm()
    if form.validate_on_submit():
        admin = Admin(
            name=form.name.data,
            username=form.username.data,
            email=form.email.data,
            password=generate_password_hash(form.password.data),
            is_superadmin=form.is_superadmin.data == "True"
        )
        db.session.add(admin)
        db.session.commit()
        return redirect(url_for("admin.admin_list"))
    return render_template("add_admin.html", form=form)

@admin_bp.route("/edit_admin/<int:admin_id>", methods=["GET", "POST"])
@login_required
@superadmin_required
def edit_admin(admin_id):
    admin = Admin.query.get_or_404(admin_id)
    form = AdminForm(obj=admin)
    if form.validate_on_submit():
        form.populate_obj(admin)
        admin.password = generate_password_hash(form.password.data)
        db.session.commit()
        return redirect(url_for("admin.admin_list"))
    return render_template("edit_admin.html", form=form, admin=admin)

@admin_bp.route("/delete_admin/<int:admin_id>", methods=["POST"])
@login_required
@superadmin_required
def delete_admin(admin_id):
    admin = Admin.query.get_or_404(admin_id)
    db.session.delete(admin)
    db.session.commit()
    return redirect(url_for("admin.admin_list"))

# ------- PRODUCTS -------
@admin_bp.route("/add_product", methods=["GET", "POST"])
@login_required
def add_product():
    form = ProductForm()
    if form.validate_on_submit():
        product = Product()
        form.populate_obj(product)
        file = form.img_file.data
        if file:
            filename = secure_filename(file.filename)
            file.save(os.path.join("static/img", filename))
            product.img = filename
        db.session.add(product)
        db.session.commit()
        return redirect(url_for("admin.dashboard"))
    return render_template("add_product.html", form=form)

@admin_bp.route("/edit_product/<int:product_id>", methods=["GET", "POST"])
@login_required
def edit_product(product_id):
    product = Product.query.get_or_404(product_id)
    form = ProductForm(obj=product)
    if form.validate_on_submit():
        form.populate_obj(product)
        file = form.img_file.data
        if file:
            filename = secure_filename(file.filename)
            file.save(os.path.join("static/img", filename))
            product.img = filename
        db.session.commit()
        return redirect(url_for("admin.dashboard"))
    return render_template("edit_product.html", form=form, product=product)

@admin_bp.route("/delete_product/<int:product_id>", methods=["POST"])
@login_required
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    return redirect(url_for("admin.dashboard"))

# ------- CAROUSEL -------
@admin_bp.route("/carousel")
@login_required
def admin_carousel():
    carousel_items = CarouselItem.query.all()
    return render_template("admin_carousel.html", carousel_items=carousel_items, admin_name=session.get("admin_name"))

@admin_bp.route("/add_carousel_item", methods=["GET", "POST"])
@login_required
def add_carousel_item():
    form = CarouselForm()
    if form.validate_on_submit():
        item = CarouselItem()
        form.populate_obj(item)
        file = form.img_file.data
        if file:
            filename = secure_filename(file.filename)
            file.save(os.path.join("static/img", filename))
            item.img = filename
        db.session.add(item)
        db.session.commit()
        return redirect(url_for("admin.admin_carousel"))
    return render_template("add_carousel_item.html", form=form)

@admin_bp.route("/edit_carousel/<int:item_id>", methods=["GET", "POST"])
@login_required
def edit_carousel(item_id):
    item = CarouselItem.query.get_or_404(item_id)
    form = CarouselForm(obj=item)
    if form.validate_on_submit():
        form.populate_obj(item)
        file = form.img_file.data
        if file:
            filename = secure_filename(file.filename)
            file.save(os.path.join("static/img", filename))
            item.img = filename
        db.session.commit()
        return redirect(url_for("admin.admin_carousel"))
    return render_template("edit_carousel.html", form=form, item=item)

@admin_bp.route("/delete_carousel/<int:item_id>", methods=["POST"])
@login_required
def delete_carousel(item_id):
    item = CarouselItem.query.get_or_404(item_id)
    db.session.delete(item)
    db.session.commit()
    return redirect(url_for("admin.admin_carousel"))
