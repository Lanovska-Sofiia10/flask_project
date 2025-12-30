from flask import Blueprint

# Створюємо blueprint лише тут
admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

# Імпортуємо всі роут-и
from . import routes
