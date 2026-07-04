"""
Repositorio de Plantas
Principio SRP: Solo maneja operaciones sobre la coleccion 'plants'
"""

from .base import BaseRepository


class PlantsRepository(BaseRepository):
    """Repositorio para el catalogo de plantas."""

    def __init__(self):
        super().__init__("plants")

    def create_plant(self, plant_data: dict):
        """Registra una nueva planta en el catalogo."""
        plant_data["created_at"] = self._now()
        return self.insert_one(plant_data)

    def find_by_plant_id(self, plant_id: str) -> dict:
        """Busca una planta por su ID unico."""
        return self.find_one({"plant_id": plant_id})

    def search_by_name(self, name: str) -> list:
        """Busca plantas por nombre (coincidencia parcial, case-insensitive)."""
        return self.find_all({"name": {"$regex": name, "$options": "i"}})

    def get_all_plants(self) -> list:
        """Retorna el catalogo completo de plantas."""
        return self.find_all()

    def count_plants(self) -> int:
        """Retorna el total de plantas registradas."""
        return self.count()