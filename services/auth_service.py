"""
Servicio de Autenticacion con Firebase
Principio SRP: Solo maneja la verificacion de tokens de Firebase
Principio DIP: Depende de la abstraccion de Firebase Admin SDK
"""

import os
from functools import wraps
from flask import request, jsonify

# Firebase Admin SDK es opcional en desarrollo
try:
    import firebase_admin
    from firebase_admin import credentials, auth as firebase_auth

    FIREBASE_AVAILABLE = True
except ImportError:
    FIREBASE_AVAILABLE = False
    print("[Auth] ADVERTENCIA: firebase-admin no instalado. Usando modo desarrollo.")


class AuthService:
    """
    Servicio para autenticacion con Firebase.
    Principio SRP: Responsabilidad unica - solo verificacion de tokens.
    """

    _instance = None
    _initialized = False

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def initialize(self) -> None:
        """Inicializa Firebase Admin SDK."""
        if not self._initialized and FIREBASE_AVAILABLE:
            try:
                cred_path = os.environ.get(
                    "FIREBASE_CREDENTIALS", "firebase-key.json"
                )
                if os.path.exists(cred_path):
                    cred = credentials.Certificate(cred_path)
                    firebase_admin.initialize_app(cred)
                    self._initialized = True
                    print("[Auth] Firebase inicializado correctamente.")
                else:
                    print(
                        f"[Auth] Archivo de credenciales no encontrado: {cred_path}"
                    )
            except Exception as e:
                print(f"[Auth] Error inicializando Firebase: {e}")

    def verify_token(self, token: str) -> str:
        """
        Verifica un token de Firebase y retorna el UID del usuario.

        Args:
            token: Token JWT de Firebase (sin el prefijo 'Bearer ').

        Returns:
            UID del usuario autenticado.

        Raises:
            ValueError: Si el token es invalido o expiro.
        """
        # Modo desarrollo: bypass con dev-token sin pasar por Firebase
        if token == "dev-token":
            return "dev-user-uid"

        # Firebase no disponible
        if not FIREBASE_AVAILABLE or not self._initialized:
            raise ValueError("Firebase no disponible. Use 'dev-token' en desarrollo.")

        # Verificar token real de Firebase
        try:
            decoded_token = firebase_auth.verify_id_token(token)
            return decoded_token["uid"]
        except firebase_auth.InvalidIdTokenError:
            raise ValueError("Token invalido o expirado.")
        except firebase_auth.RevokedIdTokenError:
            raise ValueError("Token revocado.")
        except Exception as e:
            raise ValueError(f"Error verificando token: {str(e)}")


def firebase_auth_required(f):
    """
    Decorador para proteger rutas que requieren autenticacion.

    Uso:
        @app.route('/api/protegida')
        @firebase_auth_required
        def ruta_protegida():
            user_id = request.user_id
            ...
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")

        if not auth_header.startswith("Bearer "):
            return jsonify({
                "error": "Token no proporcionado",
                "message": "Debe incluir header Authorization: Bearer <token>"
            }), 401

        token = auth_header.split("Bearer ")[1]

        try:
            auth_service = AuthService()
            auth_service.initialize()
            user_id = auth_service.verify_token(token)
            request.user_id = user_id
        except ValueError as e:
            return jsonify({
                "error": "Autenticacion fallida",
                "message": str(e)
            }), 401

        return f(*args, **kwargs)

    return decorated_function