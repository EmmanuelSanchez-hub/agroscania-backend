"""
AgroScanIA Backend - Aplicacion Principal
Arquitectura: MVC + Patrones SOLID

Entry point de la aplicacion Flask.
Configura middlewares, registra blueprints y arranca el servidor.
"""

import os
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

from config.connection import DatabaseConnection

# ----------------------------------------------------------------------
# Inicializacion de la aplicacion Flask
# ----------------------------------------------------------------------
app = Flask(__name__)

# Configuracion basica
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "agroscania-dev-key-2024")
app.config["MAX_CONTENT_LENGTH"] = int(
    os.environ.get("MAX_CONTENT_LENGTH", 16 * 1024 * 1024)  # 16MB max upload
)

# ----------------------------------------------------------------------
# Middlewares
# ----------------------------------------------------------------------

# CORS - Permitir peticiones desde el frontend
CORS(
    app,
    origins=[
        "http://localhost:3000",
        "http://localhost:8081",
        "https://agroscania.app",
        "*",  # Permitir todo en desarrollo
    ],
    methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
    supports_credentials=True,
)

# ----------------------------------------------------------------------
# Rate Limiting (opcional, requiere flask-limiter)
# ----------------------------------------------------------------------
try:
    from flask_limiter import Limiter
    from flask_limiter.util import get_remote_address

    limiter = Limiter(
        app=app,
        key_func=get_remote_address,
        default_limits=[os.environ.get("RATE_LIMIT", "100 per day, 20 per hour")],
        storage_uri="memory://",
    )
    print("[App] Rate limiting configurado.")
except ImportError:
    print("[App] flask-limiter no instalado. Rate limiting desactivado.")

# ----------------------------------------------------------------------
# Headers de Seguridad (opcional, requiere flask-talisman)
# ----------------------------------------------------------------------
try:
    from flask_talisman import Talisman

    Talisman(
        app,
        force_https=False,  # False en desarrollo
        strict_transport_security=False,
        content_security_policy=None,  # Desactivado para API REST
    )
    print("[App] Talisman (seguridad HTTP) configurado.")
except ImportError:
    print("[App] flask-talisman no instalado. Headers de seguridad desactivados.")

# ----------------------------------------------------------------------
# Registro de Blueprints (Rutas)
# Principio SRP: Cada blueprint maneja un grupo de endpoints
# ----------------------------------------------------------------------
from routes.prediction_routes import prediction_bp
from routes.api_routes import api_bp

app.register_blueprint(prediction_bp)
app.register_blueprint(api_bp)

# ----------------------------------------------------------------------
# Rutas base
# ----------------------------------------------------------------------


@app.route("/")
def index():
    """Ruta raiz - Informacion de la API."""
    return {
        "service": "AgroScanIA Backend API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/api/health",
        "endpoints": {
            "health": "GET /api/health",
            "predict": "POST /api/predict (auth required)",
            "plants": "GET /api/plants",
            "plants_search": "GET /api/plants/search?q=",
            "diseases": "GET /api/diseases/<plant>",
            "history": "GET /api/history (auth required)",
            "history_stats": "GET /api/history/stats (auth required)",
            "recommendations": "GET /api/recommendations/<plant>?lat=X&lng=Y",
        },
    }


# ----------------------------------------------------------------------
# Manejadores de errores globales
# ----------------------------------------------------------------------


@app.errorhandler(404)
def not_found(error):
    """Manejador de rutas no encontradas."""
    return {
        "error": "Ruta no encontrada",
        "message": "El endpoint solicitado no existe.",
        "status_code": 404,
    }, 404


@app.errorhandler(405)
def method_not_allowed(error):
    """Manejador de metodo HTTP no permitido."""
    return {
        "error": "Metodo no permitido",
        "message": "El metodo HTTP utilizado no esta permitido para esta ruta.",
        "status_code": 405,
    }, 405


@app.errorhandler(500)
def internal_error(error):
    """Manejador de errores internos del servidor."""
    return {
        "error": "Error interno del servidor",
        "message": "Ocurrio un error inesperado. Intente nuevamente.",
        "status_code": 500,
    }, 500


@app.errorhandler(413)
def too_large(error):
    """Manejador de archivo demasiado grande."""
    return {
        "error": "Archivo demasiado grande",
        "message": "El archivo excede el tamano maximo permitido.",
        "status_code": 413,
    }, 413


# ----------------------------------------------------------------------
# Inicializacion de conexion a base de datos (al arrancar)
# ----------------------------------------------------------------------
def init_database():
    """Inicializa la conexion a MongoDB Atlas."""
    try:
        db = DatabaseConnection()
        db.connect()
        print("[App] Base de datos inicializada correctamente.")
    except Exception as e:
        print(f"[App] ADVERTENCIA: No se pudo conectar a MongoDB: {e}")
        print("[App] La aplicacion funcionara sin persistencia de datos.")


# ----------------------------------------------------------------------
# Punto de entrada
# ----------------------------------------------------------------------
if __name__ == "__main__":
    print("=" * 60)
    print("  AgroScanIA Backend API v1.0.0")
    print("  Servidor Flask iniciando...")
    print("=" * 60)

    # Inicializar base de datos
    init_database()

    # Iniciar servidor
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_ENV", "development") == "development"

    # ----------------------------------------------------------------
    # Ngrok - Tunel publico (solo en desarrollo)
    # ----------------------------------------------------------------
    ngrok_url = None
    ngrok_token = os.environ.get("NGROK_AUTH_TOKEN", "")
    if ngrok_token and os.environ.get("FLASK_ENV") == "development":
        try:
            import subprocess
            import time

            # 1. Matar todos los procesos ngrok huerfanos
            subprocess.run(
                ["taskkill", "/f", "/im", "ngrok.exe"],
                capture_output=True,
                shell=True,
            )
            time.sleep(3)  # Esperar a que ngrok cloud libere el endpoint

            from pyngrok import ngrok

            ngrok.set_auth_token(ngrok_token)

            # 2. Conectar con reintentos (el endpoint fantasma se libera tras ~30s)
            max_retries = 3
            for attempt in range(1, max_retries + 1):
                try:
                    http_tunnel = ngrok.connect(port, "http")
                    ngrok_url = http_tunnel.public_url
                    break
                except Exception as retry_err:
                    if attempt < max_retries:
                        print(
                            f"  [Ngrok] Intento {attempt}/{max_retries} fallido, "
                            f"reintentando en 10s..."
                        )
                        time.sleep(10)
                    else:
                        raise retry_err

            print("-" * 40)
            print(f"  [Ngrok] Tunel publico activo:")
            print(f"  [Ngrok] {ngrok_url}")
            print(f"  [Ngrok] Health: {ngrok_url}/api/health")
            print(f"  [Ngrok] Predict: {ngrok_url}/api/predict")
            print("-" * 40)
        except ImportError:
            print("[Ngrok] pyngrok no instalado. Ejecuta: pip install pyngrok")
        except Exception as e:
            print(f"[Ngrok] Error al iniciar tunel: {e}")

    app.run(
        host="0.0.0.0",
        port=port,
        debug=debug,
    )
