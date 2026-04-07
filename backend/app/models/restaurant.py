from app import db
from datetime import datetime

class Restaurant(db.Model):
    """Restaurant model"""
    __tablename__ = 'restaurants'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text)
    cuisine_type = db.Column(db.String(50))
    rating = db.Column(db.Float, default=0)
    address = db.Column(db.String(255), nullable=False)
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    image_url = db.Column(db.String(255))
    is_open = db.Column(db.Boolean, default=True)
    delivery_fee = db.Column(db.Float, default=0)
    estimated_delivery_time = db.Column(db.Integer)  # in minutes
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    menu_items = db.relationship('MenuItem', backref='restaurant', lazy=True, cascade='all, delete-orphan')
    orders = db.relationship('Order', backref='restaurant', lazy=True)
    
    def to_dict(self):
        """Convert restaurant to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'cuisine_type': self.cuisine_type,
            'rating': self.rating,
            'address': self.address,
            'phone': self.phone,
            'image_url': self.image_url,
            'is_open': self.is_open,
            'delivery_fee': self.delivery_fee,
            'estimated_delivery_time': self.estimated_delivery_time,
            'created_at': self.created_at.isoformat()
        }
