# auth_ui.py

import streamlit as st
import time
from infrastructure.config.config import get_connection, get_user_role

def set_login_style():
    st.markdown("""
    <style>
        .main { background-color: #f8f9fa; }
        .stButton>button {
            background-color: #e83e8c; color: white; border: none; padding: 10px 24px;
            border-radius: 8px; font-size: 16px; font-weight: 500; transition: all 0.3s; width: 100%;
        }
        .stButton>button:hover {
            background-color: #d33682; transform: translateY(-2px); box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }
        .login-container {
            max-width: 480px; margin: 0 auto; padding: 2rem; border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1); background-color: white;
        }
        .title { color: #e83e8c; text-align: center; margin-bottom: 1.5rem; }
        .footer { text-align: center; margin-top: 2rem; color: #6c757d; font-size: 14px; }
    </style>
    """, unsafe_allow_html=True)

def mostrar_login():
    set_login_style()

    with st.container():
        _, col_login, _ = st.columns([1, 1.5, 1])
        with col_login:
            st.markdown('<div class="login-container">', unsafe_allow_html=True)
            st.markdown('<h1 class="title">Boutique Cherry 🍒</h1>', unsafe_allow_html=True)

            with st.form("form_login"):
                username = st.text_input("Nombre de usuario", placeholder="Ingresa tu usuario")
                password = st.text_input("Contraseña", type="password", placeholder="Ingresa tu contraseña")

                if st.form_submit_button("Ingresar al sistema"):
                    if not username or not password:
                        st.error("⚠️ Todos los campos son requeridos.")
                    else:
                        with st.spinner("Verificando..."):
                            try:
                                conn = get_connection(username=username, password=password)
                                rol = get_user_role(conn, username)

                                if rol not in ("admin", "vendedor", "invitado"):
                                    st.error("❌ No tienes un rol autorizado para acceder.")
                                    conn.close()
                                    return

                                st.success(f"¡Bienvenido, {username}! Rol: {rol}")
                                st.session_state['autenticado'] = True
                                st.session_state['usuario'] = username
                                st.session_state['rol'] = rol
                                st.session_state['conn'] = conn
                                time.sleep(1)
                                st.rerun()

                            except Exception as e:
                                st.error(f"❌ Error al conectar: {e}")

            st.markdown('<div class="footer">Boutique Cherry &copy; 2025</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

def cerrar_sesion():
    if st.session_state.get('autenticado'):
        with st.spinner("Cerrando sesión..."):
            conn = st.session_state.get('conn')
            if conn:
                conn.close()

            for key in list(st.session_state.keys()):
                del st.session_state[key]

            time.sleep(1)
            st.rerun()
