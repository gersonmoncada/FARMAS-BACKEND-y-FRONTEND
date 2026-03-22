import Layout from "../componentes/Layout";

function Ventas() {
  return (
    <Layout>
      <div className="page-header">
        <div>
          <h2>Ventas</h2>
          <p>Registro de ventas y facturación</p>
        </div>
        <button className="btn-primary">Nueva venta</button>
      </div>

      <div className="content-grid">
        <div className="card">
          <h3>Ventas recientes</h3>
          <div className="table-like">
            <div className="table-row header">
              <span>Cliente</span>
              <span>Total</span>
              <span>Fecha</span>
            </div>
            <div className="table-row">
              <span>Juan Pérez</span>
              <span>L 250.00</span>
              <span>20/03/2026</span>
            </div>
            <div className="table-row">
              <span>María López</span>
              <span>L 480.00</span>
              <span>20/03/2026</span>
            </div>
          </div>
        </div>

        <div className="card">
          <h3>Resumen de ventas</h3>
          <div className="info-list">
            <p><strong>Total del día:</strong> L 8,540.00</p>
            <p><strong>Ventas realizadas:</strong> 23</p>
            <p><strong>Factura más alta:</strong> L 1,250.00</p>
          </div>
        </div>
      </div>
    </Layout>
  );
}

export default Ventas;