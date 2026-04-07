from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Order, OrderItem, MenuItem, User

orders_bp = Blueprint('orders', __name__, url_prefix='/api/orders')

@orders_bp.route('', methods=['GET'])
@jwt_required()
def get_orders():
    """Get orders for current user"""
    try:
        current_user_id = get_jwt_identity()
        
        orders = Order.query.filter_by(user_id=current_user_id).all()
        
        return jsonify({
            'orders': [order.to_dict() for order in orders]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@orders_bp.route('/<int:order_id>', methods=['GET'])
@jwt_required()
def get_order(order_id):
    """Get specific order details"""
    try:
        current_user_id = get_jwt_identity()
        order = Order.query.get_or_404(order_id)
        
        # Check if user owns this order or is admin
        if order.user_id != current_user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        return jsonify(order.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 404

@orders_bp.route('', methods=['POST'])
@jwt_required()
def create_order():
    """Create a new order"""
    try:
        current_user_id = get_jwt_identity()
        data = request.get_json()
        
        # Validate input
        if not data.get('restaurant_id') or not data.get('items'):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Calculate total
        total_amount = 0
        order_items = []
        
        for item_data in data['items']:
            menu_item = MenuItem.query.get(item_data['menu_item_id'])
            if not menu_item:
                return jsonify({'error': f'Menu item {item_data["menu_item_id"]} not found'}), 404
            
            quantity = item_data['quantity']
            price = menu_item.price * quantity
            total_amount += price
            
            order_items.append({
                'menu_item_id': menu_item.id,
                'quantity': quantity,
                'price': menu_item.price,
                'special_instructions': item_data.get('special_instructions', '')
            })
        
        # Create order
        order = Order(
            user_id=current_user_id,
            restaurant_id=data['restaurant_id'],
            delivery_address=data.get('delivery_address'),
            total_amount=total_amount,
            delivery_fee=data.get('delivery_fee', 0),
            notes=data.get('notes')
        )
        
        db.session.add(order)
        db.session.flush()
        
        # Add order items
        for item_data in order_items:
            order_item = OrderItem(
                order_id=order.id,
                menu_item_id=item_data['menu_item_id'],
                quantity=item_data['quantity'],
                price=item_data['price'],
                special_instructions=item_data['special_instructions']
            )
            db.session.add(order_item)
        
        db.session.commit()
        
        return jsonify({
            'message': 'Order created successfully',
            'order': order.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@orders_bp.route('/<int:order_id>', methods=['PUT'])
@jwt_required()
def update_order_status(order_id):
    """Update order status"""
    try:
        current_user_id = get_jwt_identity()
        order = Order.query.get_or_404(order_id)
        
        # Check authorization
        if order.user_id != current_user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        data = request.get_json()
        new_status = data.get('status')
        
        if not new_status:
            return jsonify({'error': 'Status is required'}), 400
        
        order.status = new_status
        db.session.commit()
        
        return jsonify({
            'message': 'Order updated successfully',
            'order': order.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@orders_bp.route('/<int:order_id>/cancel', methods=['POST'])
@jwt_required()
def cancel_order(order_id):
    """Cancel an order"""
    try:
        current_user_id = get_jwt_identity()
        order = Order.query.get_or_404(order_id)
        
        if order.user_id != current_user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        if order.status in ['delivered', 'cancelled']:
            return jsonify({'error': f'Cannot cancel order with status: {order.status}'}), 400
        
        order.status = 'cancelled'
        db.session.commit()
        
        return jsonify({
            'message': 'Order cancelled successfully',
            'order': order.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
