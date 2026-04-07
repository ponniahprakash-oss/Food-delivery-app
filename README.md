# Food Delivery App

A full-stack web application for food delivery service.

## Features

- **User Authentication**: Register and login with JWT authentication
- **Restaurant Management**: Browse restaurants and menus
- **Order Management**: Place orders, track status, and manage deliveries
- **Real-time Updates**: Order status tracking
- **User Profiles**: Manage delivery addresses and preferences
- **Payment Integration**: Ready for payment gateway integration

## Tech Stack

### Backend
- **Framework**: Flask
- **Database**: SQLite (development), PostgreSQL (production)
- **Authentication**: Flask-JWT-Extended
- **ORM**: SQLAlchemy
- **API**: RESTful API with Flask-CORS

### Frontend  
- **Library**: React
- **State Management**: Redux (optional)
- **Styling**: CSS/Tailwind CSS (optional)
- **HTTP Client**: Axios/Fetch API

## Project Structure

```
food-delivery/
├── backend/
│   ├── app/
│   │   ├── models/        # Database models
│   │   ├── routes/        # API endpoints
│   │   └── __init__.py    # App initialization
│   ├── requirements.txt    # Python dependencies
│   ├── config.py          # Configuration settings
│   ├── run.py             # Application entry point
│   └── .env               # Environment variables
├── frontend/
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── pages/         # Page components
│   │   ├── services/      # API services
│   │   └── App.js         # Main app component
│   └── package.json       # Node dependencies
└── README.md
```

## Getting Started

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Activate virtual environment**:
   ```bash
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables** (edit `.env` file)

5. **Run the Flask server**:
   ```bash
   python run.py
   ```

The API will be available at `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start development server**:
   ```bash
   npm start
   ```

The app will open at `http://localhost:3000`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user

### Restaurants
- `GET /api/restaurants` - Get all restaurants
- `GET /api/restaurants/<id>` - Get restaurant details
- `GET /api/restaurants/<id>/menu` - Get restaurant menu
- `POST /api/restaurants` - Create restaurant (admin)

### Orders
- `GET /api/orders` - Get user's orders
- `GET /api/orders/<id>` - Get order details
- `POST /api/orders` - Create new order
- `PUT /api/orders/<id>` - Update order status
- `POST /api/orders/<id>/cancel` - Cancel order

### Users
- `GET /api/users/profile` - Get user profile
- `PUT /api/users/profile` - Update user profile
- `GET /api/users/<id>` - Get user details

## Database Models

### User
- username, email, password_hash
- full_name, phone, address
- role (customer, driver, admin)
- latitude, longitude (for location)

### Restaurant
- name, description, cuisine_type
- address, phone, email
- rating, delivery_fee
- estimated_delivery_time

### MenuItem
- restaurant_id, name, description
- price, category, preparation_time
- image_url, is_available

### Order
- user_id, restaurant_id
- status (pending, confirmed, preparing, ready, on_delivery, delivered, cancelled)
- total_amount, delivery_fee, tax
- delivery_address, estimated_delivery_time

## Environment Variables

```
FLASK_ENV=development
FLASK_DEBUG=1
JWT_SECRET_KEY=your-secret-key
DATABASE_URL=sqlite:///food_delivery.db
```

## Future Enhancements

- [ ] Payment gateway integration (Stripe, PayPal)
- [ ] Real-time notifications (WebSockets)
- [ ] Google Maps integration
- [ ] Review and ratings system
- [ ] Email notifications
- [ ] Admin dashboard
- [ ] Driver app
- [ ] Analytics and reporting

## Development Tips

1. Use seed data for testing restaurants and menu items
2. Test APIs using Postman or Thunder Client
3. Enable CORS for frontend development
4. Use JWT tokens for authenticated requests

## License

MIT License - Feel free to use this project for learning or commercial purposes.

## Support

For issues and questions, please create an issue in the repository.
