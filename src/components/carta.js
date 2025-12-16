import React, { useEffect, useState } from "react";
import API from "../services/api";

function Carta({ onAgregar }) {
  const [productos, setProductos] = useState([]);

  useEffect(() => {
    API.get("/productos/")
      .then(res => setProductos(res.data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div>
      <h2>Menú Titanic - Mesa</h2>
      <ul>
        {productos.map(p => (
          <li key={p.id}>
            {p.nombre} - {p.precio}€
            <button onClick={() => onAgregar(p)}>Agregar</button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default Carta;
