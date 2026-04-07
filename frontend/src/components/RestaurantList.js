import React, { useState, useEffect } from 'react';
import { restaurantService } from '../services/api';
import '../styles/Restaurants.css';

const RestaurantList = ({ onSelectRestaurant }) => {
  const [restaurants, setRestaurants] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchRestaurants();
  }, []);

  const fetchRestaurants = async () => {
    try {
      setLoading(true);
      const response = await restaurantService.getAll();
      setRestaurants(response.data.restaurants);
      setError('');
    } catch (err) {
      setError('Failed to load restaurants');
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="loading">Loading restaurants...</div>;
  if (error) return <div className="error">{error}</div>;

  return (
    <div className="restaurants-container">
      <h1>Restaurants</h1>
      <div className="restaurants-grid">
        {restaurants.map((restaurant) => (
          <div
            key={restaurant.id}
            className="restaurant-card"
            onClick={() => onSelectRestaurant(restaurant)}
          >
            <div className="restaurant-image">
              {restaurant.image_url && (
                <img src={restaurant.image_url} alt={restaurant.name} />
              )}
            </div>
            <div className="restaurant-info">
              <h3>{restaurant.name}</h3>
              <p className="cuisine">{restaurant.cuisine_type}</p>
              <div className="restaurant-meta">
                <span className="rating">⭐ {restaurant.rating}</span>
                <span className="delivery">
                  🚗 ${restaurant.delivery_fee} | {restaurant.estimated_delivery_time} min
                </span>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default RestaurantList;
