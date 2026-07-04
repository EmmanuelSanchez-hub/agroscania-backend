"""
Conexion a MongoDB Atlas (Singleton)
Principio: Single Responsibility - Solo maneja la conexion
"""

import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError

# ----------------------------------------------------------------------
# Configuracion de entorno
# ----------------------------------------------------------------------
MONGO_URI = os.environ.get(
    "MONGO_URI",
    "mongodb+srv://usuario:password@cluster.mongodb.net/agroscania"
)
DATABASE_NAME = os.environ.get("DATABASE_NAME", "agroscania")


class DatabaseConnection:
    """
    Singleton para la conexion a MongoDB Atlas.
    Responsabilidad unica: gestionar la conexion a la base de datos.
    """

    _instance = None
    _client = None
    _db = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def connect(self) -> None:
        """Establece la conexion con MongoDB Atlas."""
        if self._client is None:
            try:
                self._client = MongoClient(
                    MONGO_URI,
                    serverSelectionTimeoutMS=5000,
                    connectTimeoutMS=5000
                )
                self._client.admin.command("ping")
                self._db = self._client[DATABASE_NAME]
                print(f"[DB] Conectado a MongoDB Atlas - BD: {DATABASE_NAME}")
            except (ConnectionFailure, ServerSelectionTimeoutError) as e:
                print(f"[DB] Error de conexion a MongoDB: {e}")
                raise

    def get_db(self):
        """Retorna la instancia de base de datos."""
        if self._db is None:
            self.connect()
        return self._db

    def get_collection(self, name: str):
        """Retorna una coleccion especifica."""
        if self._db is None:
            self.connect()
        return self._db[name]

    def close(self) -> None:
        """Cierra la conexion a MongoDB."""
        if self._client:
            self._client.close()
            self._client = None
            self._db = None
            print("[DB] Conexion a MongoDB cerrada.")