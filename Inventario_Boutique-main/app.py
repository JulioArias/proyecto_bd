import streamlit as st
from collections import defaultdict

# --- Importación de Componentes y Vistas ---
from infrastructure.auth.auth_ui import mostrar_login, cerrar_sesion

# --- Importación de las páginas desde la carpeta 'views' ---
from presentation.views.dashboard_page import mostrar_dashboard_page
from presentation.views.admin_access_page import mostrar_admin_access_page
from presentation.views.proveedores_page import mostrar_proveedores_page
from presentation.views.categorias_page import mostrar_categorias_page
from presentation.views.marcas_page import mostrar_marcas_page
from presentation.views.clientes_page import mostrar_clientes_page
from presentation.views.productos_page import mostrar_productos_page
from presentation.views.compras_page import mostrar_compras_page
from presentation.views.ventas_page import mostrar_ventas_page
from presentation.views.usuarios_page import mostrar_usuarios_page
from presentation.views.bitacora_page import mostrar_bitacora_page
from presentation.views.reportes_page import mostrar_reportes_page

# =============================================================================
# MAPA DE ÍCONOS PARA EL MENÚ
# =============================================================================
ICON_MAP = {
    "dashboard": "📊", "admin_access": "🔐", "productos_lista": "📦",
    "productos_crear": "➕", "marcas_lista": "🏷️", "categorias_lista": "🗂️",
    "compras_lista": "📥", "proveedores_lista": "🚚", "ventas_nueva": "🛒",
    "ventas_lista": "🧾", "clientes_lista": "👥", "usuarios_lista": "👤",
    "reportes_ventas": "📈", "bitacora": "📜",
}

# =============================================================================
# MAPEO DE CLAVES DE VISTA A FUNCIONES DE RENDERIZADO
# =============================================================================
PAGINAS = {
    "dashboard": mostrar_dashboard_page,
    "productos_lista": mostrar_productos_page,
    "productos_crear": mostrar_productos_page,
    "marcas_lista": mostrar_marcas_page,
    "categorias_lista": mostrar_categorias_page,
    "ventas_nueva": mostrar_ventas_page,
    "ventas_lista": mostrar_ventas_page,
    "compras_lista": mostrar_compras_page,
    "proveedores_lista": mostrar_proveedores_page,
    "clientes_lista": mostrar_clientes_page,
    "usuarios_lista": mostrar_usuarios_page,
    "reportes_ventas": mostrar_reportes_page,
    "bitacora": mostrar_bitacora_page,
    "admin_access": mostrar_admin_access_page,
}

# =============================================================================
# MENÚ DINÁMICO ACTUALIZADO
# =============================================================================
def mostrar_menu_dinamico():
    from collections import defaultdict

    with st.sidebar:
        usuario = st.session_state.get('usuario', 'Usuario')
        rol = st.session_state.get('rol', 'rol_actual')

        st.markdown(f"""
        <div style="text-align: center; margin-bottom: 15px;">
            <h3 style="color: #e83e8c; margin: 0;">🍒 Boutique Cherry</h3>
            <div style="font-size: 13px; color: #6c757d; margin-top: 5px;">
                {usuario} ({rol})
            </div>
        </div>
        <hr style="margin: 0 0 10px 0; border-color: #f8f9fa;">
        """, unsafe_allow_html=True)

        if rol == 'admin':
            paginas_disponibles = list(PAGINAS.keys())
        elif rol == 'vendedor':
            paginas_disponibles = [
                "dashboard", "productos_lista", "ventas_lista", "ventas_nueva",
                "clientes_lista", "compras_lista", "proveedores_lista"
            ]
        elif rol == 'invitado':
            paginas_disponibles = ["dashboard"]
        else:
            st.error("❌ Rol no autorizado.")
            cerrar_sesion()
            return

        menu_por_modulo = defaultdict(list)
        for clave in paginas_disponibles:
            modulo = "General"
            menu_por_modulo[modulo].append({
                'nombre': clave,
                'titulo': clave.replace("_", " ").title(),
                'modulo': modulo
            })

        pagina_actual = st.session_state.get("pagina_actual", "dashboard")

        for modulo, vistas in sorted(menu_por_modulo.items()):
            with st.expander(f"**{modulo}**", expanded=True):
                for vista in vistas:
                    is_active = (pagina_actual == vista['nombre'])
                    icon = ICON_MAP.get(vista['nombre'], "📄")
                    label = f"{icon} {vista['titulo']}"

                    if st.button(label, key=f"nav_{vista['nombre']}", use_container_width=True,
                                 type="primary" if is_active else "secondary"):
                        st.session_state.pagina_actual = vista['nombre']
                        st.rerun()

        st.markdown("<hr style='margin: 10px 0 15px 0; border-color: #f8f9fa;'>", unsafe_allow_html=True)
        if st.button("🚪 Cerrar sesión", use_container_width=True):
            cerrar_sesion()

# =============================================================================
# INTERFAZ PRINCIPAL
# =============================================================================
def mostrar_interfaz_principal():
    mostrar_menu_dinamico()

    if 'pagina_actual' not in st.session_state:
        st.session_state.pagina_actual = 'dashboard'

    pagina_actual_key = st.session_state.get("pagina_actual")

    main_content = st.container()
    if pagina_actual_key and pagina_actual_key in PAGINAS:
        with main_content:
            PAGINAS[pagina_actual_key]()
    else:
        with main_content:
            st.error(f"La página '{pagina_actual_key}' no está disponible.")
            st.info("Por favor, contacta al administrador.")

# =============================================================================
# MAIN
# =============================================================================
def main():
    st.set_page_config(page_title="Boutique Cherry", page_icon="🍒", layout="wide", initial_sidebar_state="expanded")
    if 'autenticado' not in st.session_state or not st.session_state.autenticado:
        mostrar_login()
    else:
        mostrar_interfaz_principal()

if __name__ == "__main__":
    main()
