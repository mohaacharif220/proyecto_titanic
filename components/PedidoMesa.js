import React, { useState } from "react";
import API from "../services/api";
import Carta from "./Carta";

function PedidoMesa({ mesaId, cajaId }) {
  const [pedido, setPedido] = useState([]);

  const agregarProducto = (producto) => {
    const existente = pedido.find(p => p.id === producto.id);
    if (existente) {
      setPedido(pedido.map(p => p.id === producto.id ? {...p, cantidad: p.cantidad + 1} : p));
    } else {
      setPedido([...pedido, {...producto, cantidad: 1}]);
    }
  };

  const enviarPedido = () => {
    if(pedido.length === 0) {
      alert("No hay productos en el pedido.");
      return;
    }

    API.post("/pedidos/", {
      mesa_id: mesaId,
      caja_id: cajaId,
      productos: pedido.map(p => ({ producto_id: p.id, cantidad: p.cantidad }))
    })
    .then(res => {
      alert(`Pedido enviado! Total: ${res.data.total}€`);
      setPedido([]); // limpiar pedido después de enviar
    })
    .catch(err => {
      console.error(err);
      alert("Error al enviar el pedido");
    });
  };

  return (
    <div>
      <Carta onAgregar={agregarProducto} />
      <h3>Pedido Actual</h3>
      <ul>
        {pedido.map(p => (
          <li key={p.id}>
            {p.nombre} x {p.cantidad} = {(p.cantidad * p.precio).toFixed(2)}€
          </li>
        ))}
      </ul>
      <p>
        Total: {pedido.reduce((sum, p) => sum + p.precio * p.cantidad, 0).toFixed(2)}€
      </p>
      <button onClick={enviarPedido} disabled={pedido.length === 0}>Confirmar Pedido</button>
    </div>
  );
}

export default PedidoMesa;
