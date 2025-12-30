from flask import render_template

from models import Product, CarouselItem

from . import public_bp

@public_bp.route("/")
def index():
    products = Product.query.limit(3)
    carousel_items = CarouselItem.query.all()
    return render_template("index.html", products=products, carousel_items=carousel_items)

@public_bp.route("/products")
def products_page():
    products = Product.query.all()
    return render_template("products.html", products=products)

@public_bp.route("/product/<int:product_id>")
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template("product_detail.html", product=product)
