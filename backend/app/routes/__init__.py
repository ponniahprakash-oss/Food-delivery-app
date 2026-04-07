from flask import Blueprint

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')
restaurants_bp = Blueprint('restaurants', __name__, url_prefix='/api/restaurants')
orders_bp = Blueprint('orders', __name__, url_prefix='/api/orders')
users_bp = Blueprint('users', __name__, url_prefix='/api/users')

from .auth import auth_bp
from .restaurants import restaurants_bp
from .orders import orders_bp
from .users import users_bp

__all__ = ['auth_bp', 'restaurants_bp', 'orders_bp', 'users_bp']
