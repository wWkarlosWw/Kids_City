import React from 'react';
import './hero.css';
import heroImage from '../assets/hero.jpg'; 

const Hero = () => {
  return (
    <div 
      className="hero" 
      style={{ backgroundImage: `url(${heroImage})` }}
    >
      <div className="hero-content">
        <h1>Bienvenido a Kidscity</h1>
        <p>El mejor lugar para trabajar y jugar</p>
        <button className="hero-btn">Empezar ahora</button>
      </div>
    </div>
  );
};

export default Hero;