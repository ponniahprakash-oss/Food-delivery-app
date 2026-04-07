# Food Delivery App - Setup Instructions

## Quick Start

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Activate virtual environment (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Seed the database with sample data
python seed.py

# Run the Flask server
python run.py
```

Server will run on `http://localhost:5000`

### 2. Frontend Setup

```bash
# In a new terminal, navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start the development server
npm start
```

App will open at `http://localhost:3000`

## Testing the App

### Demo Credentials
- **Username**: john@example.com
- **Password**: password123

## Project Features

✅ User Authentication (Register/Login)
✅ Browse Restaurants
✅ View Restaurant Menus
✅ Place Orders
✅ Order History
✅ Order Tracking
✅ User Profile Management

## API Documentation

### Running on the Backend

All APIs are available at `http://localhost:5000/api`

### Key Endpoints

**Auth**
- POST `/auth/register` - Create new account
- POST `/auth/login` - Login to account
- POST `/auth/logout` - Logout

**Restaurants**
- GET `/restaurants` - List all restaurants
- GET `/restaurants/<id>` - Get restaurant details
- GET `/restaurants/<id>/menu` - Get menu items

**Orders**
- GET `/orders` - Get user's orders
- POST `/orders` - Create new order
- GET `/orders/<id>` - Get order details
- PUT `/orders/<id>` - Update order status
- POST `/orders/<id>/cancel` - Cancel order

**Users**
- GET `/users/profile` - Get current user
- PUT `/users/profile` - Update user profile

## Next Steps

1. ✅ Backend API is ready
2. ✅ Frontend app is ready
3. 🔄 Consider adding:
   - Payment gateway (Stripe/PayPal)
   - Real-time notifications
   - Google Maps integration
   - More advanced features

Happy coding! 🍔🍕🍣
