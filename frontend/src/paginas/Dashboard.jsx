import Layout from "../componentes/Layout";

function Dashboard() {
  return (
    <Layout>
      <div className="page-header">
        <div>
          <h2>Dashboard</h2>
          <p>Resumen general del sistema FARMAS</p>
        </div>
      </div>

      <section className="stats-grid">
        <div className="stat-card">
          <h3>Total Productos</h3>
          <p className="stat-value">128</p>
          <span>Inventario registrado</span>
        </div>

        <div className="stat-card">
          <h3>Ventas del Día</h3>
          <p className="stat-value">L 12,450.00</p>
          <span>Resumen rápido</span>
        </div>

        <div className="stat-card">
          <h3>Compras del Mes</h3>
          <p className="stat-value">L 48,300.00</p>
          <span>Último acumulado</span>
        </div>

        <div className="stat-card">
          <h3>Alertas Activas</h3>
          <p className="stat-value">6</p>
          <span>Stock y vencimientos</span>
        </div>
      </section>

      <section className="grid-2">
        <div className="card">
          <h3>Movimientos recientes</h3>
          <table className="table">
            <thead>
              <tr>
                <th>Tipo</th>
                <th>Detalle</th>
                <th>Fecha</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>Venta</td>
                <td>Paracetamol x 3 unidades</td>
                <td>21/03/2026</td>
              </tr>
              <tr>
                <td>Compra</td>
                <td>Ingreso de lote Amoxicilina</td>
                <td>21/03/2026</td>
              </tr>
              <tr>
                <td>Anulación</td>
                <td>Factura #45 anulada</td>
                <td>20/03/2026</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div className="card">
          <h3>Resumen operativo</h3>
          <div className="mini-list">
            <div className="mini-item">
              <strong>Clientes registrados</strong>
              <span>84</span>
            </div>
            <div className="mini-item">
              <strong>Proveedores activos</strong>
              <span>19</span>
            </div>
            <div className="mini-item">
              <strong>Lotes por vencer</strong>
              <span>4</span>
            </div>
            <div className="mini-item">
              <strong>Libro de ventas</strong>
              <span>Actualizado</span>
            </div>
          </div>
        </div>
      </section>

      <section className="grid-2">
        <div className="card">
          <h3>Productos con poco stock</h3>
          <ul className="simple-list">
            <li>Ibuprofeno 400mg — 5 unidades</li>
            <li>Vitamina C — 3 unidades</li>
            <li>Jarabe para tos — 2 unidades</li>
          </ul>
        </div>

        <div className="card">
          <h3>Lotes próximos a vencer</h3>
          <ul className="simple-list">
            <li>Amoxicilina lote AX-203 — 12/04/2026</li>
            <li>Loratadina lote LR-118 — 20/04/2026</li>
            <li>Diclofenaco lote DC-301 — 28/04/2026</li>
          </ul>
        </div>
      </section>
    </Layout>
  );
}

export default Dashboard;