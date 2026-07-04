"""
Repositorio base abstracto
Principio ISP (Interface Segregation): Interfaz limpia con operaciones esenciales
Principio DIP (Dependency Inversion): Depende de la abstraccion DatabaseConnection
"""

from abc import ABC, abstractmethod
from datetime import datetime
from bson.objectid import ObjectId
from config.connection import DatabaseConnection


def _serialize_doc(doc: dict) -> dict:
    """Convierte ObjectId a string para que sea JSON serializable."""
    if doc and "_id" in doc:
        if isinstance(doc["_id"], ObjectId):
            doc["_id"] = str(doc["_id"])
        elif isinstance(doc["_id"], dict) and "$oid" in doc["_id"]:
            doc["_id"] = doc["_id"]["$oid"]
        else:
            doc["_id"] = str(doc["_id"])
    return doc


class BaseRepository(ABC):
    """
    Clase abstracta que define el contrato para todos los repositorios.
    Principio LSP (Liskov Substitution): Cualquier subclase puede sustituir a esta.
    """

    def __init__(self, collection_name: str):
        self._db_connection = DatabaseConnection()
        self._collection = self._db_connection.get_collection(collection_name)
        self._collection_name = collection_name

    @property
    def collection(self):
        """Acceso protegido a la coleccion."""
        return self._collection

    def find_all(self, query: dict = None) -> list:
        """Retorna todos los documentos que coinciden con el query."""
        docs = list(self.collection.find(query or {}))
        return [_serialize_doc(doc) for doc in docs]

    def find_by_id(self, doc_id: str) -> dict:
        """Busca un documento por su ObjectId."""
        doc = self.collection.find_one({"_id": ObjectId(doc_id)})
        return _serialize_doc(doc) if doc else None

    def find_one(self, query: dict) -> dict:
        """Busca un documento que coincida con el query."""
        doc = self.collection.find_one(query)
        return _serialize_doc(doc) if doc else None

    def insert_one(self, document: dict):
        """Inserta un documento en la coleccion."""
        return self.collection.insert_one(document)

    def update_one(self, query: dict, update_data: dict):
        """Actualiza un documento."""
        return self.collection.update_one(query, {"$set": update_data})

    def delete_one(self, query: dict):
        """Elimina un documento."""
        return self.collection.delete_one(query)

    def count(self, query: dict = None) -> int:
        """Cuenta documentos que coinciden con el query."""
        return self.collection.count_documents(query or {})

    @staticmethod
    def _now():
        """Helper para timestamp actual."""
        return datetime.utcnow()