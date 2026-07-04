# Backend AgroScanIA

API REST para la detección de enfermedades en plantas usando inteligencia artificial.

## Estructura del Proyecto

```
Backend/
├── app.py                          # Entry point - Aplicación Flask
├── requirements.txt                # Dependencias Python
├── README.md                       # Documentación del backend
├── config/
│   ├── __init__.py
│   ├── connection.py               # Conexión MongoDB (Singleton)
│   └── database.py                 # (Legacy) Configuración original
├── repositories/
│   ├── __init__.py
│   ├── base.py                     # Repositorio base abstracto
│   ├── users.py                    # Repositorio de usuarios
│   ├── plants.py                   # Repositorio de plantas
│   ├── diseases.py                 # Repositorio de enfermedades
│   ├── predictions.py              # Repositorio de predicciones
│   └── weather.py                  # Repositorio de datos meteorológicos
├── services/
│   ├── __init__.py
│   ├── model_service.py            # Servicio de IA con PyTorch (Singleton)
│   ├── weather_service.py          # Servicio de clima externo
│   └── auth_service.py             # Servicio de autenticación Firebase
├── routes/
│   ├── __init__.py
│   ├── prediction_routes.py        # Endpoints de predicción
│   └── api_routes.py               # Endpoints de consulta general
├── utils/
│   ├── __init__.py
│   ├── image_processor.py          # Validación y procesamiento de imágenes
│   └── disease_info.py             # Catálogo de enfermedades y tratamientos
└── model/
    └── plant_disease_model.pt      # Modelo PyTorch entrenado (opcional)
```

## Arquitectura y Principios SOLID

### SRP - Single Responsibility Principle (Principio de Responsabilidad Única)

Cada clase tiene **una sola razón para cambiar**:

| Archivo | Responsabilidad Única |
|---------|----------------------|
| `config/connection.py` | Solo gestiona la conexión a MongoDB |
| `repositories/users.py` | Solo operaciones CRUD sobre colección `users` |
| `repositories/plants.py` | Solo operaciones CRUD sobre colección `plants` |
| `repositories/diseases.py` | Solo operaciones CRUD sobre colección `diseases` |
| `repositories/predictions.py` | Solo operaciones CRUD sobre colección `predictions` |
| `repositories/weather.py` | Solo operaciones CRUD sobre colección `weather_data` |
| `services/model_service.py` | Solo carga y predicción del modelo IA |
| `services/weather_service.py` | Solo obtención de datos climáticos externos |
| `services/auth_service.py` | Solo verificación de tokens Firebase |
| `utils/image_processor.py` | Solo validación y preprocesamiento de imágenes |
| `utils/disease_info.py` | Solo catálogo de información de enfermedades |
| `routes/prediction_routes.py` | Solo endpoints relacionados con predicción |
| `routes/api_routes.py` | Solo endpoints de consulta (historial, catálogo, clima) |

### OCP - Open/Closed Principle (Principio Abierto/Cerrado)

- **Abierto a extensión**: Nuevas enfermedades se agregan al diccionario `DISEASE_CATALOG` sin modificar código existente
- **Abierto a extensión**: Nuevos formatos de imagen se agregan a `ALLOWED_EXTENSIONS` sin modificar lógica
- **Cerrado a modificación**: Las clases base no necesitan cambios para agregar nuevas funcionalidades

### LSP - Liskov Substitution Principle (Principio de Sustitución de Liskov)

- `BaseRepository` es abstracta y cualquier subclase (`UsersRepository`, `PlantsRepository`, etc.) puede sustituirla
- Los repositorios hijos no alteran el comportamiento esperado de los métodos heredados

### ISP - Interface Segregation Principle (Principio de Segregación de Interfaces)

- `BaseRepository` expone solo métodos esenciales (find, insert, update, delete)
- Cada repositorio concreto agrega solo los métodos específicos que necesita
- No se fuerza a ninguna clase a implementar métodos que no usa

### DIP - Dependency Inversion Principle (Principio de Inversión de Dependencias)

- Los servicios dependen de abstracciones, no de implementaciones concretas
- `WeatherService` depende de `WeatherRepository` (abstracción), no de MongoDB directamente
- `AuthService` usa el decorador `firebase_auth_required` que abstrae la verificación de tokens
- Los blueprints de Flask permiten desacoplar rutas de la aplicación principal

## API Endpoints

| Endpoint | Método | Auth | Descripción |
|----------|--------|------|-------------|
| `/` | GET | No | Información de la API |
| `/api/health` | GET | No | Health check |
| `/api/predict` | POST | **Sí** | Predecir planta/enfermedad desde imagen |
| `/api/plants` | GET | No | Listar plantas soportadas |
| `/api/plants/search?q=` | GET | No | Buscar plantas por nombre |
| `/api/diseases/<plant>` | GET | No | Enfermedades de una planta |
| `/api/history` | GET | **Sí** | Historial de predicciones del usuario |
| `/api/history/stats` | GET | **Sí** | Estadísticas de predicciones |
| `/api/recommendations/<plant>` | GET | No | Recomendaciones con datos de clima |

### Ejemplo: Predicción

**Request:**
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Authorization: Bearer dev-token" \
  -F "image=@planta.jpg"
```

**Response:**
```json
{
  "plant_name": "Tomate",
  "disease_name": "Tizón Temprano",
  "is_healthy": false,
  "confidence": 0.95,
  "treatment": "Aplicar fungicidas a base de clorotalonil...",
  "disease_info": {
    "name": "Tizón Temprano",
    "description": "Enfermedad fúngica causada por Alternaria solani...",
    "severity": "alta",
    "prevention": ["Rotación de cultivos", "Eliminar residuos de cosecha"],
    "treatment": "1. Aplicar fungicidas..."
  }
}
```

## Instalación y Ejecución

### Requisitos previos

- Python 3.9+ (3.14 compatible)
- MongoDB Atlas (cuenta gratuita) o MongoDB local
- (Opcional) Firebase project para autenticación

### 1. Clonar y configurar entorno

```bash
cd Backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar variables de entorno (opcional)

```bash
# Windows
set MONGO_URI=mongodb+srv://usuario:password@cluster.mongodb.net/agroscania
set SECRET_KEY=tu-clave-secreta
set FLASK_ENV=development

# Linux/Mac
export MONGO_URI=mongodb+srv://usuario:password@cluster.mongodb.net/agroscania
export SECRET_KEY=tu-clave-secreta
export FLASK_ENV=development
```

### 4. Ejecutar

```bash
python app.py
```

El servidor arranca en `http://localhost:5000`

### 5. Verificar funcionamiento

```bash
curl http://localhost:5000/api/health
```

### Modo desarrollo

El backend funciona sin necesidad de:
- **MongoDB**: La app advierte pero sigue funcionando (sin persistencia)
- **Modelo .pt**: Usa ResNet18 automáticamente desde torchvision
- **Firebase**: Usar token `dev-token` para autenticación

## Modelo de IA

El sistema utiliza **PyTorch 2.12+** con tres estrategias de carga automática:

### 1. Modelo personalizado PlantVillage (prioritario)
- **Archivo**: `model/plant_disease_model.pt`
- **Arquitectura**: CNN con 4 capas convolucionales + clasificador
- **Origen**: Entrenado con [PlantVillage Dataset](https://www.kaggle.com/datasets/emmarex/plantdisease)
- **Ventaja**: Alta precisión (~99%) en plantas entrenadas

### 2. ResNet18 preentrenado (fallback automático)
- **Modelo**: ResNet18 de torchvision (se descarga automáticamente)
- **Ventaja**: No requiere archivo externo, listo para usar
- **Precisión**: Mejorable con fine-tuning en PlantVillage

### 3. Modo simulación
- Funciona sin GPU ni modelo
- Predicciones aleatorias para testing de API
- Ideal para desarrollo frontend

### Plantas soportadas (38 clases)

Apple, Blueberry, Cherry, Corn, Grape, Orange, Peach, Pepper bell, Potato, Raspberry, Soybean, Squash, Strawberry, Tomato

- **Formato entrada**: 224x224px RGB

## Base de Datos (MongoDB Atlas)

### Colecciones

| Colección | Descripción | Documento ejemplo |
|-----------|-------------|-------------------|
| `users` | Información de agricultores | `{ uid, name, email, created_at }` |
| `plants` | Catálogo de plantas | `{ plant_id, name, scientific_name }` |
| `diseases` | Enfermedades y tratamientos | `{ disease_id, plant_id, name, treatment }` |
| `predictions` | Historial de diagnósticos | `{ user_id, plant_id, disease_id, result }` |
| `weather_data` | Datos meteorológicos | `{ location, temperature, humidity }` |

## Despliegue en Railway

```bash
# Instalar Railway CLI
npm install -g railway

# Login
railway login

# Deploy
railway up
```

### Variables de entorno en Railway

```
MONGO_URI=mongodb+srv://...
SECRET_KEY=clave-secreta
FLASK_ENV=production
PORT=5000
```

## Tecnologías

| Tecnología | Versión | Uso |
|-----------|---------|-----|
| Python | 3.9+ (3.14 compatible) | Lenguaje principal |
| Flask | 3.1+ | Framework web / API REST |
| PyTorch | 2.12+ | Deep learning (modelo CNN) |
| TorchVision | 0.27+ | Modelos preentrenados (ResNet18) |
| OpenCV | 5.0+ | Procesamiento de imágenes |
| Pillow | 12.3+ | Manipulación de imágenes |
| PyMongo | 4.17+ | Driver de MongoDB |
| NumPy | 2.5+ | Operaciones numéricas |
| Requests | 2.34+ | Cliente HTTP (API de clima) |

## Licencia

MIT - Ver [LICENSE](../LICENSE) para más detalles.