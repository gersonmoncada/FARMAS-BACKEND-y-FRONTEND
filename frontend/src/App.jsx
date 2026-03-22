import { Routes, Route } from "react-router-dom";
import Login from "./paginas/Login";
import Dashboard from "./paginas/Dashboard";
import Categorias from "./paginas/Categorias";
import Productos from "./paginas/Productos";
import Clientes from "./paginas/Clientes";
import Proveedores from "./paginas/Proveedores";
import Compras from "./paginas/Compras";
import Ventas from "./paginas/Ventas";
import Alertas from "./paginas/Alertas";
import RutaPrivada from "./componentes/RutaPrivada";

function App() {
  return (
    <Routes>
      <Route path="/" element={<Login />} />
      <Route path="/dashboard" element={<RutaPrivada><Dashboard /></RutaPrivada>} />
      <Route path="/categorias" element={<RutaPrivada><Categorias /></RutaPrivada>} />
      <Route path="/productos" element={<RutaPrivada><Productos /></RutaPrivada>} />
      <Route path="/clientes" element={<RutaPrivada><Clientes /></RutaPrivada>} />
      <Route path="/proveedores" element={<RutaPrivada><Proveedores /></RutaPrivada>} />
      <Route path="/compras" element={<RutaPrivada><Compras /></RutaPrivada>} />
      <Route path="/ventas" element={<RutaPrivada><Ventas /></RutaPrivada>} />
      <Route path="/alertas" element={<RutaPrivada><Alertas /></RutaPrivada>} />
    </Routes>
  );
}

export default App;