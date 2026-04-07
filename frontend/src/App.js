import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Link, Navigate } from 'react-router-dom';
import { authService, orderService } from './services/api';
import Home from './pages/Home';
import Orders from './pages/Orders';
import Login from './components/Login';
import RestaurantList from './components/RestaurantList';
import Menu from './components/Menu';
import './styles/App.css';

function App() {
  const [user, setUser] = useState(localStorage.getItem('user') ? JSON.parse(localStorage.getItem('user')) : null);
  const [selectedRestaurant, setSelectedRestaurant] = useState(null);
  const [deliveryAddress, setDeliveryAddress] = useState('');

  const handleLogin = async (credentials) => {
    try {
      const response = await authService.login(credentials);
      const { access_token, user: userData } = response.data;
      localStorage.setItem('token', access_token);
      localStorage.setItem('user', JSON.stringify(userData));
      setUser(userData);
    } catch (error) {
      throw new Error(error.response?.data?.error || 'Login failed');
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    setUser(null);
    setSelectedRestaurant(null);
  };

  const handleOrder = async (cartItems) => {
    try {
      const orderData = {
        restaurant_id: selectedRestaurant.id,
        delivery_address: deliveryAddress || user.address,
        items: cartItems.map(item => ({
          menu_item_id: item.id,
          quantity: item.quantity,
        })),
        delivery_fee: selectedRestaurant.delivery_fee,
      };

      await orderService.create(orderData);
      alert('Order placed successfully!');
      setSelectedRestaurant(null);
    } catch (error) {
      alert('Failed to place order: ' + (error.response?.data?.error || error.message));
    }
  };

  return (
    <Router>
      <div className="app">
        <nav className="navbar">
          <div className="nav-container">
            <Link to="/" className="logo">🍔 Food Delivery</Link>
            <div className="nav-links">
              {user ? (
                <>
                  <Link to="/restaurants">Restaurants</Link>
                  <Link to="/orders">Orders</Link>
                  <span className="user-info">{user.full_name}</span>
                  <button className="logout-btn" onClick={handleLogout}>Logout</button>
                </>
              ) : (
                <Link to="/login">Login</Link>
              )}
            </div>
          </div>
        </nav>

        <main className="main-content">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route
              path="/login"
              element={user ? <Navigate to="/" /> : <Login onLogin={handleLogin} />}
            />
            <Route
              path="/restaurants"
              element={
                user ? (
                  selectedRestaurant ? (
                    <Menu
                      restaurantId={selectedRestaurant.id}
                      onOrder={handleOrder}
                    />
                  ) : (
                    <RestaurantList onSelectRestaurant={setSelectedRestaurant} />
                  )
                ) : (
                  <Navigate to="/login" />
                )
              }
            />
            <Route
              path="/orders"
              element={user ? <Orders /> : <Navigate to="/login" />}
            />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
