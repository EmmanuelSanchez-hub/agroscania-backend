# Repositories package
# Principio DIP: Depender de abstracciones, no de implementaciones concretas
from .base import BaseRepository
from .users import UsersRepository
from .plants import PlantsRepository
from .diseases import DiseasesRepository
from .predictions import PredictionsRepository
from .weather import WeatherRepository