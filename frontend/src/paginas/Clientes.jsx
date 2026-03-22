import Layout from "../componentes/Layout";

function Clientes() {
  return (
    <Layout>
      <div className="page-header">
        <div>
          <h2>Clientes</h2>
          <p>Registro y administración de clientes</p>
        </div>
        <button className="btn-primary">+ Nuevo cliente</button>
      </div>

      <div className="card">
        <div className="toolbar">
          <input type="text" placeholder="Buscar cliente..." className="input" />
        </div>

        <table className="table">
          <thead>
            <tr>
              <th>Nombre</th>
              <th>Identidad</th>
              <th>Teléfono</th>
              <th>Dirección</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>María López</td>
              <td>0801-2000-12345</td>
              <td>9999-1111</td>
              <td>Tegucigalpa</td>
            </tr>
            <tr>
              <td>Carlos Mejía</td>
              <td>0801-1999-54321</td>
              <td>9876-2222</td>
              <td>Comayagüela</td>
            </tr>
          </tbody>
        </table>
      </div>
    </Layout>
  );
}

export default Clientes;