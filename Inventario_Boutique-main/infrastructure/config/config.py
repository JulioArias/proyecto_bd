# config.py (modificado)
import psycopg2
from psycopg2.extras import DictCursor


def get_connection(username=None, user_id=None, password=None,):
    try:
        conn = psycopg2.connect(
            dbname="juliobd",
            user="postgres",
            password="123456",
            host="localhost",
            port="5432",
            client_encoding='UTF8',
            options="-c search_path=boutique,public",
            #cursor_factory=DictCursor
        )

        if user_id:  # Configuración condicional
            with conn.cursor() as cur:
                cur.execute(f"SET app.current_user_id = {user_id}")
        return conn

    except psycopg2.Error as e:
        raise RuntimeError(f"Error de DB: {e}")

def get_user_role(conn, username):
        """Obtiene el rol asignado al usuario"""
        with conn.cursor() as cur:
            cur.execute("""
                SELECT r.rolname
                FROM pg_roles r
                JOIN pg_auth_members m ON r.oid = m.roleid
                JOIN pg_roles u ON u.oid = m.member
                WHERE u.rolname = %s
            """, (username,))
            result = cur.fetchone()
            return result[0] if result else None