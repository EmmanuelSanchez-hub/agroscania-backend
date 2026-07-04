# Requerimientos del Backend - AgroScanIA

[![Python](https://img.shields.io/badge/python-3.9+-3776AB.svg?style=for-the-badge&logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/flask-2.0+-000000.svg?style=for-the-badge&logo=flask)](https://flask.palletsprojects.com/)
[![PyTorch](https://img.shields.io/badge/pytorch-2.0+-EE4C2C.svg?style=for-the-badge&logo=pytorch)](https://pytorch.org/)
[![OpenCV](https://img.shields.io/badge/opencv-4.5+-5C3EE8.svg?style=for-the-badge&logo=opencv)](https://opencv.org/)

## Tecnologías del Backend

### Python 3.9+

[![Python](https://img.shields.io/badge/python-3.9+-3776AB.svg?style=for-the-badge&logo=python)](https://www.python.org/)

Lenguaje de programación principal del backend. Se utiliza para:
- Procesamiento de imágenes con OpenCV
- Lógica del servidor y manejo de APIs
- Integración con el modelo de inteligencia artificial
- Procesamiento de datos y almacenamiento en MongoDB

**Instalación:**
```bash
# Descargar Python 3.9+ desde https://www.python.org/downloads/
# Verificar instalación
python --version
```

### Flask 2.0+

[![Flask](https://img.shields.io/badge/flask-2.0+-000000.svg?style=for-the-badge&logo=flask)](https://flask.palletsprojects.com/)

Microframework web para crear las APIs REST del proyecto:
- Manejo de rutas y endpoints
- Recepción de imágenes desde el frontend
- Envío de respuestas JSON con diagnósticos
- Integración con el modelo de IA (PyTorch/Transformers)

**Instalación:**
```bash
pip install flask
```

### PyTorch 2.12+

[![PyTorch](https://img.shields.io/badge/pytorch-2.0+-EE4C2C.svg?style=for-the-badge&logo=pytorch)](https://pytorch.org/)

Framework de deep learning para la inferencia del modelo:
- Carga y ejecución del modelo MobileNetV2 preentrenado
- Clasificación de plantas y enfermedades (38 clases)
- Procesamiento de tensores para análisis de imágenes
- Compatible con Python 3.9 a 3.14

**Instalación:**
```bash
pip install torch torchvision
```

### Transformers (Hugging Face)

[![Hugging Face](https://img.shields.io/badge/transformers-4.30+-FFD21E.svg?style=for-the-badge&logo=huggingface)](https://huggingface.co/)

Librería para cargar modelos preentrenados:
- MobileNetV2ForImageClassification
- MobileNetV2ImageProcessor (preprocesamiento)
- Descarga y carga automática desde Hugging Face Hub

**Instalación:**
```bash
pip install transformers accelerate
```

### OpenCV 4.5+

[![OpenCV](https://img.shields.io/badge/opencv-4.5+-5C3EE8.svg?style=for-the-badge&logo=opencv)](https://opencv.org/)

Biblioteca de visión por computadora para preprocesamiento:
- Preprocesamiento de imágenes (redimensionado, filtrado)
- Detección de características visuales
- Mejora de calidad de imagen antes del análisis
- Segmentación de áreas afectadas en hojas

**Instalación:**
```bash
pip install opencv-python
```

## Requerimientos (requirements.txt)

```txt
flask>=2.0.0
flask-cors>=3.0.0
torch>=2.0.0
torchvision>=0.15.0
transformers>=4.30.0
accelerate>=0.20.0
opencv-python>=4.5.0
numpy>=1.21.0
pillow>=9.0.0
pymongo>=4.0.0
datasets>=3.0.0
requests>=2.28.0
```

## Configuración del Entorno

1. **Crear entorno virtual:**
```bash
python -m venv agroscania-env
source agroscania-env/bin/activate  # Linux/Mac
agroscania-env\Scripts\activate     # Windows
```

2. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

3. **Configurar MongoDB Atlas:**
```bash
# Usar MongoDB Atlas (gratuito)
# Crear cluster en https://www.mongodb.com/atlas
```

## Estructura de Archivos del Backend

```
Backend/
├── app.py                 # Aplicación principal Flask
├── model/
│   ├── README.md               # Documentación del modelo
│   ├── model_training.py       # Script de entrenamiento
│   └── (MobileNetV2 descargado de Hugging Face)
├── routes/
│   ├── api_routes.py      # Rutas de la API
│   └── prediction_routes.py    # Rutas de predicción
├── utils/
│   ├── image_processor.py # Procesamiento de imágenes
│   └── disease_info.py    # Información de enfermedades
├── config/
│   └── database.py        # Configuración MongoDB
├── requirements.txt       # Dependencias
└── README.md             # Documentación del backend
```

## Arquitectura del Sistema

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   Frontend      │────▶│   API Flask      │────▶│   Modelo IA     │
│  (React Native) │     │   (Python)       │     │ (MobileNetV2)   │
└─────────────────┘     └──────────────────┘     └─────────────────┘
                              │                         │
                              ▼                         ▼
                       ┌──────────────────┐     ┌─────────────────┐
                       │    MongoDB       │     │    OpenCV       │
                       │  (Base de datos)│     │ (Procesamiento) │
                       └──────────────────┘     └─────────────────┘
```

## API Endpoints

| Endpoint | Método | Descripción | Parámetros |
|----------|--------|-------------|------------|
| `/api/predict` | POST | Predicción de planta/enfermedad | `image` (file) |
| `/api/plants` | GET | Listar plantas soportadas | - |
| `/api/diseases/{plant}` | GET | Enfermedades de una planta | `plant` (string) |
| `/api/history` | GET | Historial de diagnósticos | - |

## Modelo de IA Preentrenado

- **Modelo**: MobileNetV2 fine-tuned con PlantVillage
- **Framework**: PyTorch + Transformers (Hugging Face)
- **Precisión**: 95.41% en validación
- **Clases**: 38 (14 plantas + enfermedades)
- **Tamaño**: 9.5 MB (inferencia rápida en CPU)
- **Fuente**: [Hugging Face Hub](https://huggingface.co/linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification)

## Flujo de Procesamiento

1. **Recepción de imagen** desde el frontend
2. **Preprocesamiento** con MobileNetV2ImageProcessor
3. **Predicción** con MobileNetV2 (PyTorch + Transformers)
4. **Respuesta** con diagnóstico y recomendaciones
5. **Almacenamiento** en MongoDB (historial)

## Arquitectura y Patrones de Diseño

### Patrones Implementados

- **Factory Pattern**: Para crear procesadores de imágenes
- **Repository Pattern**: Para acceso a datos en MongoDB
- **Singleton Pattern**: Para carga única del modelo MobileNetV2
- **Dependency Injection**: Para inyección de dependencias

### Patrón Singleton para el Modelo de IA

```python
# Carga única del modelo MobileNetV2
class ModelService:
    _instance = None
    _model = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def load_model(self):
        if self._model is None:
            from transformers import MobileNetV2ForImageClassification
            self._model = MobileNetV2ForImageClassification.from_pretrained("model")
```

### Configuración MongoDB Atlas

```python
# Conexión a MongoDB Atlas
from pymongo import MongoClient

MONGO_URI = "mongodb+srv://usuario:password@cluster.mongodb.net/agroscania"
client = MongoClient(MONGO_URI)
db = client['agroscania']
```

## Seguridad y Validaciones

### Validaciones de Imagen

```python
# Validación de archivos recibidos
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB máximo

def validate_image(file):
    if not file:
        raise ValueError("No se proporcionó imagen")
    if file.content_type not in ['image/png', 'image/jpeg']:
        raise ValueError("Formato de imagen no válido")
    if len(file.read()) > MAX_FILE_SIZE:
        raise ValueError("Imagen demasiado grande")
```

### Rate Limiting

```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app,
    key_func=get_remote_address,
    default_limits=["100 per day", "20 per hour"]
)
```

### CORS Configuration

```python
from flask_cors import CORS

CORS(app, 
    origins=["https://agroscania.app", "http://localhost:3000"],
    methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"]
)
```

### Headers de Seguridad

```python
from flask_talisman import Talisman

Talisman(app, 
    force_https=True,
    strict_transport_security=True,
    content_security_policy={
        'default-src': "'self'",
        'img-src': "*"
    }
)
```

## Autenticación con Firebase

### Configuración Firebase Admin SDK
```python
# Instalar dependencia
pip install firebase-admin

# Configuración
import firebase_admin
from firebase_admin import auth, credentials

cred = credentials.Certificate("firebase-key.json")
firebase_admin.initialize_app(cred)
```

### Verificación de Token en Middleware
```python
def verify_firebase_token(request):
    auth_header = request.headers.get('Authorization')
    if not auth_header:
        raise ValueError("Token no proporcionado")
    
    token = auth_header.split('Bearer ')[1]
    try:
        decoded_token = auth.verify_id_token(token)
        return decoded_token['uid']
    except Exception as e:
        raise ValueError("Token inválido")
```

### Decorador para Rutas Protegidas
```python
from functools import wraps

def firebase_auth_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        user_id = verify_firebase_token(request)
        request.user_id = user_id
        return f(*args, **kwargs)
    return decorated_function

# Uso en rutas
@app.route('/api/predict', methods=['POST'])
@firebase_auth_required
def predict():
    # user_id disponible en request.user_id
    pass
```

### Flujo de Autenticación
1. **Frontend**: Login con Firebase Auth (email/password, Google, etc.)
2. **Frontend**: Obtener ID Token de Firebase
3. **Frontend**: Enviar token en header `Authorization: Bearer <token>`
4. **Backend**: Verificar token con Firebase Admin SDK
5. **Backend**: Extraer `uid` y usar como `user_id`

## Deploy en Railway

### Configuración
- **Plataforma**: Railway (gratuito con plan básico)
- **Runtime**: Python 3.9+
- **Build**: Automatic con requirements.txt

### Variables de Entorno

```bash
MONGO_URI=mongodb+srv://usuario:password@cluster.mongodb.net/agroscania
FLASK_ENV=production
SECRET_KEY=tu-clave-secreta-aqui
PORT=5000
```

### Comandos de Deploy

```bash
# Instalar Railway CLI
npm install -g railway

# Login
railway login

# Deploy
railway up

# Ver logs
railway logs
```

## Esquema de Base de Datos (3ra Forma Normal)

### Modelo Entidad-Relación

```
┌─────────────┐         ┌──────────────┐         ┌──────────────┐
│   users     │────────▶│ predictions  │────────▶│  plants      │
└─────────────┘         └──────────────┘         └──────────────┘
       │                       │                        │
       ▼                       ▼                        ▼
┌─────────────┐         ┌──────────────┐         ┌──────────────┐
│             │         │              │         │              │
│ user_id (PK)│         │pred_id (PK)  │         │plant_id (PK) │
│ name        │         │user_id (FK)  │         │name          │
│ email       │         │plant_id (FK) │         │scientific_name│
│ password    │         │disease_id(FK)│         │description   │
│ created_at  │         │image_url     │         │image_url     │
└─────────────┘         │result        │         └──────────────┘
                        │confidence    │
                        │created_at    │
                        └──────────────┘
                              │
                              ▼
                       ┌──────────────┐
                       │  diseases    │
                       └──────────────┘
                              │
                              ▼
                       ┌──────────────┐
                       │              │
                       │disease_id(PK)│
                       │name          │
                       │description   │
                       │treatment     │
                       │severity      │
                       └──────────────┘
```

### Colecciones MongoDB (Documentos)

#### users
```javascript
{
  _id: ObjectId("..."),
  user_id: "uuid-generado",
  name: "Juan Pérez",
  email: "juan@example.com",
  password: "hash-bcrypt",
  created_at: ISODate("2024-01-01"),
  updated_at: ISODate("2024-01-01")
}
```

#### plants
```javascript
{
  _id: ObjectId("..."),
  plant_id: "tomato_001",
  name: "Tomate",
  scientific_name: "Solanum lycopersicum",
  description: "Planta de tomate común",
  image_url: "https://...",
  created_at: ISODate("2024-01-01")
}
```

#### diseases
```javascript
{
  _id: ObjectId("..."),
  disease_id: "early_blight_001",
  plant_id: "tomato_001",
  name: "Tizón Temprano",
  description: "Enfermedad fúngica...",
  treatment: "Aplicar fungicida...",
  severity: "alta",
  created_at: ISODate("2024-01-01")
}
```

#### predictions
```javascript
{
  _id: ObjectId("..."),
  pred_id: "pred_001",
  user_id: "uuid-generado",
  plant_id: "tomato_001",
  disease_id: "early_blight_001",
  image_url: "https://storage.imagen...",
  result: {
    plant_name: "Tomate",
    disease_name: "Tizón Temprano",
    confidence: 0.95
  },
  created_at: ISODate("2024-01-01")
}
```

### Índices Recomendados

```javascript
// Índices para optimizar consultas
db.users.createIndex({ "email": 1 }, { unique: true })
db.predictions.createIndex({ "user_id": 1, "created_at": -1 })
db.predictions.createIndex({ "plant_id": 1 })
db.diseases.createIndex({ "plant_id": 1 })
```

## Vistas y Agregaciones

### Vista: Historial de Predicciones por Usuario
```javascript
db.createView("user_predictions", "predictions", [
  {
    $lookup: {
      from: "plants",
      localField: "plant_id",
      foreignField: "plant_id",
      as: "plant_info"
    }
  },
  {
    $lookup: {
      from: "diseases",
      localField: "disease_id",
      foreignField: "disease_id",
      as: "disease_info"
    }
  },
  {
    $unwind: "$plant_info"
  },
  {
    $unwind: "$disease_info"
  },
  {
    $project: {
      _id: 0,
      pred_id: 1,
      plant_name: "$plant_info.name",
      disease_name: "$disease_info.name",
      confidence: 1,
      created_at: 1
    }
  }
])
```

### Agregación: Estadísticas de Enfermedades
```javascript
db.predictions.aggregate([
  {
    $group: {
      _id: "$disease_id",
      count: { $sum: 1 },
      avg_confidence: { $avg: "$result.confidence" }
    }
  },
  {
    $sort: { count: -1 }
  }
])
```

## Integración de Datos Meteorológicos

### Colección weather_data
```javascript
{
  _id: ObjectId("..."),
  location: {
    lat: -12.0432,
    lng: -77.0456
  },
  temperature: 25.5,
  humidity: 65,
  rainfall: 0,
  conditions: "sunny",
  recorded_at: ISODate("2024-01-01"),
  plant_id: "tomato_001"
}
```

### API de Clima (OpenWeatherMap - Gratuito)
```python
# Integración con API meteorológica
import requests

def get_weather_data(lat, lng):
    API_KEY = "tu-api-key"
    url = f"https://api.openweathermap.org/data/2.5/weather"
    params = {
        'lat': lat,
        'lon': lng,
        'appid': API_KEY,
        'units': 'metric'
    }
    response = requests.get(url, params=params)
    return response.json()
```

### Endpoint: Recomendaciones con Clima
```
GET /api/recommendations/{plant}?lat=-12.0432&lng=-77.0456
```

## Notas Importantes

- Todas las tecnologías son **gratuitas y de código abierto**
- No se requiere licencia comercial para uso del proyecto
- Compatible con sistemas Linux, Windows y macOS
- El modelo preentrenado no requiere GPU para inferencia
- Requiere GPU solo para re-entrenamiento (opcional)