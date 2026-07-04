# Modelo de IA - AgroScanIA

## Modelo Preentrenado: MobileNetV2 ✅

[![Hugging Face](https://img.shields.io/badge/HuggingFace-MobileNetV2-yellow)](https://huggingface.co/linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification)
[![Status](https://img.shields.io/badge/status-descargado%20y%20funcionando-brightgreen)]()

**El modelo YA ESTÁ descargado y funcionando. No necesitas entrenarlo.**

### Características

| Propiedad | Valor |
|-----------|-------|
| Arquitectura | MobileNetV2 (Google) |
| Fine-tuning | PlantVillage Dataset |
| Clases | 38 (plantas + enfermedades) |
| Precisión | 95.41% en validación |
| Tamaño del modelo | ~9.5 MB |
| Formato entrada | 224×224 RGB |
| Framework | PyTorch + Transformers |
| Origen | [Hugging Face Hub](https://huggingface.co/linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification) |

### Carga automática

Al iniciar `model_service.py`, el modelo se carga automáticamente en este orden de prioridad:

1. **MobileNetV2 preentrenado** ← Este es el que se usa actualmente (95.41% accuracy)
2. **Modelo .pt personalizado** ← Si existe `plant_disease_model.pt`
3. **Modo simulación** ← Si no hay modelo disponible

```
[IA] MobileNetV2 preentrenado cargado (38 clases).
[IA] Precisión reportada: 95.41% en PlantVillage.
```

## Dataset: PlantVillage

El modelo fue entrenado con el dataset público **PlantVillage**:

- **162,916 imágenes** de hojas de plantas
- **38 clases** (plantas sanas y enfermas)
- **14 especies** de plantas
- **Licencia**: CC BY 4.0 (uso libre y gratuito)
- **Origen**: [Kaggle](https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset) | [GitHub](https://github.com/spMohanty/PlantVillage-Dataset)

### Carga del dataset (solo si quieres re-entrenar)

```python
from datasets import load_dataset

dataset = load_dataset("mohanty/PlantVillage")
# train: 129,783 imágenes
# test:   33,133 imágenes
```

## Clases del modelo (38)

| # | Planta | Enfermedad |
|---|--------|------------|
| 0 | Apple | Apple Scab |
| 1 | Apple | Black Rot |
| 2 | Apple | Cedar Apple Rust |
| 3 | Apple | **Saludable** |
| 4 | Blueberry | **Saludable** |
| 5 | Cherry | Powdery Mildew |
| 6 | Cherry | **Saludable** |
| 7 | Corn | Cercospora / Gray Leaf Spot |
| 8 | Corn | Common Rust |
| 9 | Corn | Northern Leaf Blight |
| 10 | Corn | **Saludable** |
| 11 | Grape | Black Rot |
| 12 | Grape | Esca (Black Measles) |
| 13 | Grape | Isariopsis Leaf Spot |
| 14 | Grape | **Saludable** |
| 15 | Orange | Citrus Greening |
| 16 | Peach | Bacterial Spot |
| 17 | Peach | **Saludable** |
| 18 | Pepper Bell | Bacterial Spot |
| 19 | Pepper Bell | **Saludable** |
| 20 | Potato | Early Blight |
| 21 | Potato | Late Blight |
| 22 | Potato | **Saludable** |
| 23 | Raspberry | **Saludable** |
| 24 | Soybean | **Saludable** |
| 25 | Squash | Powdery Mildew |
| 26 | Strawberry | Leaf Scorch |
| 27 | Strawberry | **Saludable** |
| 28 | Tomato | Bacterial Spot |
| 29 | Tomato | Early Blight |
| 30 | Tomato | Late Blight |
| 31 | Tomato | Leaf Mold |
| 32 | Tomato | Septoria Leaf Spot |
| 33 | Tomato | Spider Mites |
| 34 | Tomato | Target Spot |
| 35 | Tomato | Yellow Leaf Curl Virus |
| 36 | Tomato | Mosaic Virus |
| 37 | Tomato | **Saludable** |

## Uso desde la API

```python
from services.model_service import ModelService
from PIL import Image

service = ModelService()

# Con una imagen real de una hoja
image = Image.open("hoja_tomate.jpg").convert("RGB")
result = service.predict(image)

print(result["plant_name"])    # "Tomato"
print(result["disease_name"])  # "Early Blight"
print(result["confidence"])    # 0.97
print(result["treatment"])     # "Aplicar fungicidas..."
```

## ¿Quieres re-entrenar?

Si necesitas una arquitectura personalizada, puedes usar `model_training.py`:

```bash
cd Backend
pip install torch torchvision datasets
python model/model_training.py
```

Esto entrenará una CNN propia con ~1.5M parámetros desde cero (~6-10h en CPU, ~30-60min en GPU).

## Licencia

- **Modelo**: Open Source (Hugging Face)
- **Dataset**: CC BY 4.0
- **Paper original**: Mohanty, S. P., Hughes, D. P., & Salathé, M. (2016). Using deep learning for image-based plant disease detection. Frontiers in Plant Science, 7, 1419.