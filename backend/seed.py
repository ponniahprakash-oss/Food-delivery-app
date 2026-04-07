"""
Database seeding script to populate the database with sample data
"""
from app import create_app, db
from app.models import User, Restaurant, MenuItem, Order, OrderItem
from datetime import datetime, timedelta

app = create_app('development')

def seed_database():
    """Populate database with sample data"""
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()

        # Create sample users
        users = [
            User(
                username='john_doe',
                email='john@example.com',
                full_name='John Doe',
                phone='555-0001',
                address='123 Main St, City',
                latitude=40.7128,
                longitude=-74.0060,
                role='customer'
            ),
            User(
                username='jane_smith',
                email='jane@example.com',
                full_name='Jane Smith',
                phone='555-0002',
                address='456 Oak Ave, City',
                latitude=40.7150,
                longitude=-74.0080,
                role='driver'
            ),
        ]

        for user in users:
            user.set_password('password123')
            db.session.add(user)

        db.session.commit()

        # Create sample restaurants
        restaurants = [
            Restaurant(
                name='Pizza Palace',
                description='Delicious Italian pizzas and pasta',
                cuisine_type='Italian',
                address='789 Pizza Lane, City',
                latitude=40.7200,
                longitude=-74.0100,
                phone='555-1001',
                email='pizza@example.com',
                rating=4.5,
                delivery_fee=2.99,
                estimated_delivery_time=30,
                is_open=True
            ),
            Restaurant(
                name='Burger Barn',
                description='Juicy burgers and fries',
                cuisine_type='American',
                address='321 Burger St, City',
                latitude=40.7180,
                longitude=-74.0090,
                phone='555-1002',
                email='burgers@example.com',
                rating=4.3,
                delivery_fee=1.99,
                estimated_delivery_time=25,
                is_open=True
            ),
            Restaurant(
                name='Sushi Supreme',
                description='Fresh and authentic sushi',
                cuisine_type='Japanese',
                address='654 Sushi Rd, City',
                latitude=40.7160,
                longitude=-74.0070,
                phone='555-1003',
                email='sushi@example.com',
                rating=4.7,
                delivery_fee=3.99,
                estimated_delivery_time=35,
                is_open=True
            ),
        ]

        db.session.add_all(restaurants)
        db.session.commit()

        # Create sample menu items
        menu_items = [
            # Pizza Palace items
            MenuItem(
                restaurant_id=restaurants[0].id,
                name='Margherita Pizza',
                description='Classic pizza with tomato, mozzarella, and basil',
                price=12.99,
                category='Pizza',
                is_available=True,
                preparation_time=15
            ),
            MenuItem(
                restaurant_id=restaurants[0].id,
                name='Pepperoni Pizza',
                description='Pizza with pepperoni and cheese',
                price=13.99,
                category='Pizza',
                is_available=True,
                preparation_time=15
            ),
            MenuItem(
                restaurant_id=restaurants[0].id,
                name='Spaghetti Carbonara',
                description='Creamy pasta with bacon and cheese',
                price=11.99,
                category='Pasta',
                is_available=True,
                preparation_time=12
            ),
            # Burger Barn items
            MenuItem(
                restaurant_id=restaurants[1].id,
                name='Classic Burger',
                description='Beef patty with lettuce, tomato, and onion',
                price=9.99,
                category='Burgers',
                is_available=True,
                preparation_time=10
            ),
            MenuItem(
                restaurant_id=restaurants[1].id,
                name='Double Cheeseburger',
                description='Two beef patties with double cheese',
                price=11.99,
                category='Burgers',
                is_available=True,
                preparation_time=12
            ),
            MenuItem(
                restaurant_id=restaurants[1].id,
                name='French Fries',
                description='Crispy golden fries',
                price=3.99,
                category='Sides',
                is_available=True,
                preparation_time=5
            ),
            # Sushi Supreme items
            MenuItem(
                restaurant_id=restaurants[2].id,
                name='California Roll',
                description='Crab, avocado, and cucumber',
                price=8.99,
                category='Rolls',
                is_available=True,
                preparation_time=8
            ),
            MenuItem(
                restaurant_id=restaurants[2].id,
                name='Spicy Tuna Roll',
                description='Spicy tuna with jalapeno',
                price=9.99,
                category='Rolls',
                is_available=True,
                preparation_time=8
            ),
            MenuItem(
                restaurant_id=restaurants[2].id,
                name='Nigiri Assortment',
                description='Selection of 10 nigiri pieces',
                price=15.99,
                category='Nigiri',
                is_available=True,
                preparation_time=10
            ),
        ]

        db.session.add_all(menu_items)
        db.session.commit()

        # Create sample orders
        order = Order(
            user_id=users[0].id,
            restaurant_id=restaurants[0].id,
            delivery_address='123 Main St, City',
            status='delivered',
            total_amount=26.98,
            delivery_fee=2.99,
            tax=2.50,
            estimated_delivery_time=30,
            driver_id=users[1].id,
            delivered_at=datetime.utcnow() - timedelta(days=1)
        )

        db.session.add(order)
        db.session.commit()

        # Add items to order
        order_items = [
            OrderItem(
                order_id=order.id,
                menu_item_id=menu_items[0].id,
                quantity=1,
                price=12.99
            ),
            OrderItem(
                order_id=order.id,
                menu_item_id=menu_items[2].id,
                quantity=1,
                price=11.99
            ),
        ]

        db.session.add_all(order_items)
        db.session.commit()

        print("Database seeded successfully!")

if __name__ == '__main__':
    seed_database()
