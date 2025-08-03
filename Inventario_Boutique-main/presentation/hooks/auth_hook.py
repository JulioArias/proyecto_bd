from infrastructure.config.config import get_connection
from psycopg2 import OperationalError


class AuthHook:
    """
    Encapsula la lógica de autenticación y manejo de sesión.
    """

    def login(self, nombre_usuario: str, contrasena: str) -> dict or None:
        """
        Intenta conectarse a PostgreSQL con las credenciales.
        Si se logra, retorna conexión y nombre de usuario.
        """
        try:
            conn = get_connection(nombre_usuario, contrasena)
            return {
                'usuario': nombre_usuario,
                'conn': conn
            }
        except OperationalError:
            return None  # Credenciales inválidas
        except Exception as e:
            return None  # Otro error

    def logout(self, conn):
        """
        Cierra la conexión activa.
        """
        if conn:
            try:
                conn.close()
            except:
                pass  # Ignorar errores de cierre

# Instancia única para toda la app
auth_hook = AuthHook()
