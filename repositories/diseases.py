"""
Repositorio de Enfermedades
Principio SRP: Solo maneja operaciones sobre la coleccion 'diseases'
"""

from .base import BaseRepository


class DiseasesRepository(BaseRepository):
    """Repositorio para el catalogo de enfermedades."""

    def __init__(self):
        super().__init__("diseases")

    def create_disease(self, disease_data: dict):
        """Registra una nueva enfermedad en el catalogo."""
        disease_data["created_at"] = self._now()
        return self.insert_one(disease_data)

    def find_by_disease_id(self, disease_id: str) -> dict:
        """Busca una enfermedad por su ID unico."""
        return self.find_one({"disease_id": disease_id})

    def find_by_plant(self, plant_id: str) -> list:
        """Busca todas las enfermedades asociadas a una planta."""
        return self.find_all({"plant_id": plant_id})