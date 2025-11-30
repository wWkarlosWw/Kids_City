import React from 'react';
import './Navbar.css';
import logoKcity from '../assets/logo.png'
const Navbar = () => {
  return (
    <nav className="navbar">
      
      <div className="navbar-logo">
        <img src = {logoKcity} alt="Kcity"/>
      </div>
      <ul className="navbar-links">
        <li><a href="#inicio">Inicio</a></li>
        <li><a href="#acercade">Acerda de</a></li>
        <li><a href="#ubicacion">Ubicacion</a></li>
      </ul>
            <button className="navbar-btn">Iniciar sesion</button>
    </nav>
  );
};

export default Navbar;