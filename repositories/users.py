"""
Repositorio de Usuarios
Principio SRP: Solo maneja operaciones sobre la coleccion 'users'
"""

from .base import BaseRepository


class UsersRepository(BaseRepository):
    """Repositorio para la coleccion 'users'."""

    def __init__(self):
        super().__init__("users")

    def create_user(self, user_data: dict):
        """Crea un nuevo usuario con timestamps."""
        user_data["created_at"] = self._now()
        user_data["updated_at"] = self._now()
        return self.insert_one(user_data)

    def find_by_email(self, email: str) -> dict:
        """Busca un usuario por su email."""
        return self.find_one({"email": email})

    def find_by_uid(self, uid: str) -> dict:
        """Busca un usuario por su UID de Firebase."""
        return self.find_one({"uid": uid})

    def update_user(self, uid: str, update_data: dict):
        """Actualiza datos de un usuario."""
        update_data["updated_at"] = self._now()
        return self.update_one({"uid": uid}, update_data)