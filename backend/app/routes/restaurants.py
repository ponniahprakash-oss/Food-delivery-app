from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Restaurant, MenuItem

restaurants_bp = Blueprint('restaurants', __name__, url_prefix='/api/restaurants')

@restaurants_bp.route('', methods=['GET'])
def get_restaurants():
    """Get all restaurants"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        restaurants = Restaurant.query.filter_by(is_active=True).paginate(
            page=page, per_page=per_page
        )
        
        return jsonify({
            'restaurants': [r.to_dict() for r in restaurants.items],
            'total': restaurants.total,
            'pages': restaurants.pages,
            'current_page': page
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@restaurants_bp.route('/<int:restaurant_id>', methods=['GET'])
def get_restaurant(restaurant_id):
    """Get restaurant by ID with menu items"""
    try:
        restaurant = Restaurant.query.get_or_404(restaurant_id)
        
        return jsonify({
            **restaurant.to_dict(),
            'menu': [item.to_dict() for item in restaurant.menu_items]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 404

@restaurants_bp.route('/<int:restaurant_id>/menu', methods=['GET'])
def get_menu(restaurant_id):
    """Get menu items for a restaurant"""
    try:
        restaurant = Restaurant.query.get_or_404(restaurant_id)
        
        category = request.args.get('category')
        query = MenuItem.query.filter_by(
            restaurant_id=restaurant_id,
            is_available=True
        )
        
        if category:
            query = query.filter_by(category=category)
        
        items = query.all()
        
        return jsonify({
            'restaurant_id': restaurant_id,
            'items': [item.to_dict() for item in items]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 404

@restaurants_bp.route('', methods=['POST'])
@jwt_required()
def create_restaurant():
    """Create a new restaurant (admin only)"""
    try:
        current_user_id = get_jwt_identity()
        # Add admin check here
        
        data = request.get_json()
        
        restaurant = Restaurant(
            name=data.get('name'),
            description=data.get('description'),
            cuisine_type=data.get('cuisine_type'),
            address=data.get('address'),
            phone=data.get('phone'),
            email=data.get('email'),
            delivery_fee=data.get('delivery_fee', 0),
            estimated_delivery_time=data.get('estimated_delivery_time', 30)
        )
        
        db.session.add(restaurant)
        db.session.commit()
        
        return jsonify({
            'message': 'Restaurant created successfully',
            'restaurant': restaurant.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
