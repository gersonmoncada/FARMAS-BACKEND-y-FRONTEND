import Layout from "../componentes/Layout";

function Productos() {
  return (
    <Layout>
      <div className="page-header">
        <div>
          <h2>Productos</h2>
          <p>Gestión y consulta de productos farmacéuticos</p>
        </div>
        <button className="btn-primary">+ Nuevo producto</button>
      </div>

      <div className="card">
        <div className="toolbar">
          <input type="text" placeholder="Buscar producto..." className="input" />
          <select className="input">
            <option>Todas las categorías</option>
            <option>Analgésicos</option>
            <option>Antibióticos</option>
          </select>
        </div>

        <table className="table">
          <thead>
            <tr>
              <th>Código</th>
              <th>Producto</th>
              <th>Categoría</th>
              <th>Precio</th>
              <th>Stock</th>
              <th>Estado</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>P001</td>
              <td>Paracetamol 500mg</td>
              <td>Analgésicos</td>
              <td>L 25.00</td>
              <td>45</td>
              <td><span className="status ok">Disponible</span></td>
            </tr>
            <tr>
              <td>P002</td>
              <td>Ibuprofeno 400mg</td>
              <td>Analgésicos</td>
              <td>L 38.00</td>
              <td>5</td>
              <td><span className="status warning">Stock bajo</span></td>
            </tr>
          </tbody>
        </table>
      </div>
    </Layout>
  );
}

export default Productos;