import React from "react";
import { BrowserRouter as Router, Route, Routes } from "react-router-dom";
import PedidoMesa from "./components/PedidoMesa";

function App() {
  return (
    <Router>
      <Routes>
        {/* Página de mesa 1 */}
        <Route path="/mesa/1" element={<PedidoMesa mesaId={1} cajaId={1} />} />
      </Routes>
    </Router>
  );
}

export default App;
