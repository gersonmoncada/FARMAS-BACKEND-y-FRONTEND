import { useEffect, useState } from "react";
import Layout from "../componentes/Layout";
import api from "../api/axios";

function Categorias() {
  const [categorias, setCategorias] = useState([]);
  const [nombre, setNombre] = useState("");
  const [error, setError] = useState("");

  const cargarCategorias = async () => {
    try {
      const res = await api.get("/categorias/");
      setCategorias(res.data.results || res.data || []);
    } catch (err) {
  console.error("Error al crear categoría:", err.response?.data || err.message);
  setError(JSON.stringify(err.response?.data) || "No se pudo crear la categoría");
}
  };

  const crearCategoria = async (e) => {
    e.preventDefault();
    setError("");

    try {
      await api.post("/categorias/", { nombre });
      setNombre("");
      cargarCategorias();
    } catch (err) {
      console.error("Error al crear categoría:", err);
      setError("No se pudo crear la categoría");
    }
  };

  useEffect(() => {
    cargarCategorias();
  }, []);

  return (
    <Layout>
      <h1>Categorías</h1>

      <form onSubmit={crearCategoria} style={{ marginBottom: "20px" }}>
        <input
          type="text"
          placeholder="Nombre de categoría"
          value={nombre}
          onChange={(e) => setNombre(e.target.value)}
          style={{ padding: "8px", marginRight: "10px" }}
        />
        <button type="submit">Guardar</button>
      </form>

      {error && <p style={{ color: "red" }}>{error}</p>}

      <table border="1" cellPadding="10" style={{ background: "white", width: "100%" }}>
        <thead>
          <tr>
            <th>ID</th>
            <th>Nombre</th>
          </tr>
        </thead>
        <tbody>
          {Array.isArray(categorias) &&
            categorias.map((cat) => (
              <tr key={cat.id}>
                <td>{cat.id}</td>
                <td>{cat.nombre}</td>
              </tr>
            ))}
        </tbody>
      </table>
    </Layout>
  );
}

export default Categorias;