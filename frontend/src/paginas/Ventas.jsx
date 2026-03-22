import Layout from "../componentes/Layout";

function Compras() {
  return (
    <Layout>
      <div className="page-header">
        <div>
          <h2>Compras</h2>
          <p>Registro y seguimiento de compras</p>
        </div>
        <button className="btn-primary">Nueva compra</button>
      </div>

      <div className="content-grid">
        <div className="card">
          <h3>Compras recientes</h3>
          <div className="table-like">
            <div className="table-row header">
              <span>Proveedor</span>
              <span>Total</span>
              <span>Fecha</span>
            </div>
            <div className="table-row">
              <span>Distribuidora Médica</span>
              <span>L 12,500.00</span>
              <span>20/03/2026</span>
            </div>
            <div className="table-row">
              <span>Farmacia Central</span>
              <span>L 8,900.00</span>
              <span>19/03/2026</span>
            </div>
          </div>
        </div>

        <div className="card">
          <h3>Resumen de compras</h3>
          <div className="info-list">
            <p><strong>Total del mes:</strong> L 42,800.00</p>
            <p><strong>Compras registradas:</strong> 11</p>
            <p><strong>Última compra:</strong> Hoy</p>
          </div>
        </div>
      </div>
    </Layout>
  );
}

export default Compras;