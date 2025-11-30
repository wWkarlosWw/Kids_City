import React from 'react';
import './info.css'; 

const Info = () => {
  return (
    <section className="info-container">
      
      <div className="info-text">
        <h2>Sobre Nosotros</h2>
        <p>
          Somos un ambiente donde tu familia es libre de trabajar y cuidar, contamos con espacios de trabajo para que puedas enfocarte en tus actividades, mientras que tus hijos juegan en nuestros ambientes infantiles
        </p>
        <br />
        <h3>Horarios de Atención</h3>
        <p>Lunes a Viernes: 9:00 AM - 6:00 PM</p>
      </div>

      
      <div className="info-map">
        
        <iframe 
          src="https://www.google.com/maps/embed?pb=!1m16!1m12!1m3!1d1496.627511749239!2d-66.17917440294704!3d-17.37589617219353!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!2m1!1skidscity!5e0!3m2!1ses-419!2sbo!4v1764467791926!5m2!1ses-419!2sbo" 
          width="100%" 
          height="100%" 
          style={{border:0}} 
          loading="lazy">
        </iframe>
      </div>

    </section>
  );
};

export default Info;