import { Link, useLocation, useNavigate } from "react-router-dom";
import { useEffect, useState } from "react";
import api from "../api/axios";

function Layout({ children }) {
  const location = useLocation();
  const navigate = useNavigate();

  const [usuario, setUsuario] = useState(null);
  const [cargandoUsuario, setCargandoUsuario] = useState(true);

  useEffect(() => {
    const cargarUsuario = async () => {
      try {
        const res = await api.get("me/");
        setUsuario(res.data);
      } catch (error) {
        console.error("Error cargando usuario:", error);
      } finally {
        setCargandoUsuario(false);
      }
    };

    cargarUsuario();
  }, []);

  const cerrarSesion = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("refresh");
    localStorage.removeItem("username");
    navigate("/");
  };

  const linkActivo = (ruta) =>
    location.pathname === ruta ? "menu-link activo" : "menu-link";

  const nombreUsuario =
    usuario?.username || localStorage.getItem("username") || "Usuario";

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div>
          <div className="brand">
            <div className="brand-logo">F</div>
            <div>
              <h2>FARMAS</h2>
              <p>Sistema Farmacéutico</p>
            </div>
          </div>

          <div className="user-box">
            <span className="user-label">Usuario activo</span>
            <strong>{nombreUsuario}</strong>

            {cargandoUsuario ? (
              <span className="user-role">Cargando datos...</span>
            ) : usuario?.is_superuser ? (
              <span className="badge-admin">Superusuario</span>
            ) : (
              <span className="user-role">Usuario autenticado</span>
            )}
          </div>

          <nav className="menu">
            <Link to="/dashboard" className={linkActivo("/dashboard")}>
              Dashboard
            </Link>
            <Link to="/categorias" className={linkActivo("/categorias")}>
              Categorías
            </Link>
            <Link to="/productos" className={linkActivo("/productos")}>
              Productos
            </Link>
            <Link to="/clientes" className={linkActivo("/clientes")}>
              Clientes
            </Link>
            <Link to="/proveedores" className={linkActivo("/proveedores")}>
              Proveedores
            </Link>
            <Link to="/compras" className={linkActivo("/compras")}>
              Compras
            </Link>
            <Link to="/ventas" className={linkActivo("/ventas")}>
              Ventas
            </Link>
            <Link to="/alertas" className={linkActivo("/alertas")}>
              Alertas
            </Link>
          </nav>

          {usuario?.is_superuser && (
            <div className="admin-panel">
              <h3>Administración</h3>

              <a
                href="http://127.0.0.1:8000/admin/"
                target="_blank"
                rel="noreferrer"
                className="admin-link"
              >
                Panel Admin
              </a>

              <a
                href="http://127.0.0.1:8000/admin/auth/group/"
                target="_blank"
                rel="noreferrer"
                className="admin-link"
              >
                Grupos
              </a>

              <a
                href="http://127.0.0.1:8000/admin/auth/permission/"
                target="_blank"
                rel="noreferrer"
                className="admin-link"
              >
                Permisos
              </a>

              <a
                href="http://127.0.0.1:8000/admin/API/user/"
                target="_blank"
                rel="noreferrer"
                className="admin-link"
              >
                Usuarios
              </a>
            </div>
          )}
        </div>

        <button className="btn-logout" onClick={cerrarSesion}>
          Cerrar sesión
        </button>
      </aside>

      <div className="main-area">
        <header className="topbar">
          <div>
            <h1>FARMAS</h1>
            <p>Gestión general del sistema</p>
          </div>
        </header>

        <main className="content">{children}</main>
      </div>
    </div>
  );
}

export default Layout;