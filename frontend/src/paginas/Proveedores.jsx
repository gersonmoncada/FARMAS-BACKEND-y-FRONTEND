import Layout from "../componentes/Layout";

function Proveedores() {
  return (
    <Layout>
      <div className="page-header">
        <div>
          <h2>Proveedores</h2>
          <p>Control de proveedores del sistema</p>
        </div>
        <button className="btn-primary">Nuevo proveedor</button>
      </div>

      <div className="content-grid">
        <div className="card">
          <h3>Listado de proveedores</h3>
          <div className="table-like">
            <div className="table-row header">
              <span>Proveedor</span>
              <span>Teléfono</span>
              <span>Estado</span>
            </div>
            <div className="table-row">
              <span>Distribuidora Médica</span>
              <span>2233-4455</span>
              <span>Activo</span>
            </div>
            <div className="table-row">
              <span>Farmacia Central</span>
              <span>9988-7766</span>
              <span>Activo</span>
            </div>
          </div>
        </div>

        <div className="card">
          <h3>Datos rápidos</h3>
          <div className="info-list">
            <p><strong>Total proveedores:</strong> 16</p>
            <p><strong>Activos:</strong> 14</p>
            <p><strong>Inactivos:</strong> 2</p>
          </div>
        </div>
      </div>
    </Layout>
  );
}

export default Proveedores;