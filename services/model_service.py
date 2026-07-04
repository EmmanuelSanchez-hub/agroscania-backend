"""
Servicio de Modelo de IA (Singleton)
Framework: PyTorch + Transformers
Principio SRP: Solo maneja la carga y prediccion del modelo

Estrategia de carga (en orden de prioridad):
1. Modelo expandido (fine-tuning con datasets combinados) - ~150+ clases
2. MobileNetV2 preentrenado (Hugging Face) - 38 clases
3. Modelo personalizado .pt (PlantVillage CNN) - 38 clases
4. Modo simulacion (desarrollo)
"""

import os
import json
import numpy as np
from PIL import Image

# ----------------------------------------------------------------------
# Configuracion del modelo
# ----------------------------------------------------------------------
MODEL_DIR = os.path.join(os.path.dirname(__file__), "..", "model")
MODEL_PT_PATH = os.path.join(MODEL_DIR, "plant_disease_model.pt")
EXPANDED_MODEL_PATH = os.path.join(MODEL_DIR, "plant_disease_expanded")

# ----------------------------------------------------------------------
# Clases por defecto (PlantVillage 38 clases)
# Se sobreescriben si existe el modelo expandido con classes.json
# ----------------------------------------------------------------------
CLASS_NAMES = [
    "Apple___Apple_scab",
    "Apple___Black_rot",
    "Apple___Cedar_apple_rust",
    "Apple___healthy",
    "Blueberry___healthy",
    "Cherry___Powdery_mildew",
    "Cherry___healthy",
    "Corn___Cercospora_leaf_spot",
    "Corn___Common_rust",
    "Corn___Northern_Leaf_Blight",
    "Corn___healthy",
    "Grape___Black_rot",
    "Grape___Esca_(Black_Measles)",
    "Grape___Leaf_blight",
    "Grape___healthy",
    "Orange___Haunglongbing_(Citrus_greening)",
    "Peach___Bacterial_spot",
    "Peach___healthy",
    "Pepper_bell___Bacterial_spot",
    "Pepper_bell___healthy",
    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",
    "Raspberry___healthy",
    "Soybean___healthy",
    "Squash___Powdery_mildew",
    "Strawberry___Leaf_scorch",
    "Strawberry___healthy",
    "Tomato___Bacterial_spot",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot",
    "Tomato___Spider_mites",
    "Tomato___Target_Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato___Tomato_mosaic_virus",
    "Tomato___healthy",
]

IMAGE_SIZE = (224, 224)


def _load_expanded_classes():
    """
    Carga las clases del modelo expandido desde classes.json.
    Si existe, sobreescribe CLASS_NAMES global.
    """
    global CLASS_NAMES
    classes_json = os.path.join(EXPANDED_MODEL_PATH, "classes.json")
    if os.path.exists(classes_json):
        try:
            with open(classes_json, "r", encoding="utf-8") as f:
                config = json.load(f)
            expanded_classes = config.get("class_names", [])
            if expanded_classes and len(expanded_classes) > len(CLASS_NAMES):
                CLASS_NAMES = expanded_classes
                print(
                    f"[IA] Clases expandidas cargadas desde classes.json "
                    f"({len(CLASS_NAMES)} clases)"
                )
                return True
        except Exception as e:
            print(f"[IA] Error cargando classes.json: {e}")
    return False


# Intentar cargar clases expandidas al importar el modulo
EXPANDED_AVAILABLE = _load_expanded_classes()


def parse_class_name(label_str: str) -> dict:
    """
    Parsea la etiqueta del modelo MobileNetV2 en planta y enfermedad.
    Ejemplos:
      "Tomato with Early Blight" -> plant="Tomate", disease="Tizon Temprano"
      "Healthy Tomato Plant" -> plant="Tomate", disease="Saludable", is_healthy=True
    """
    is_healthy = "healthy" in label_str.lower()

    if is_healthy:
        # "Healthy Tomato Plant" -> extraer planta
        parts = label_str.replace("Healthy", "").replace("Plant", "").strip()
        plant = parts if parts else label_str
        disease = "Saludable"
    else:
        # "Tomato with Early Blight" -> planta + enfermedad
        if " with " in label_str:
            plant, disease = label_str.split(" with ", 1)
        else:
            plant = label_str
            disease = label_str

    # Limpiar nombres
    plant = plant.replace("(Maize)", "").replace("Bell ", "").strip()
    disease = disease.replace(" or Two-spotted Spider Mite", "").strip()

    return {
        "plant": plant,
        "disease": disease,
        "is_healthy": is_healthy,
    }


def get_class_id_from_label(label_str: str) -> str:
    """
    Convierte una etiqueta del modelo MobileNetV2 a class_id
    compatible con el formato PlantVillage (ej: 'Tomato___Early_blight').
    """
    parsed = parse_class_name(label_str)

    # Mapeo aproximado para encontrar el class_id
    plant_normalized = parsed["plant"].lower().replace(" ", "_")
    disease_normalized = parsed["disease"].lower().replace(" ", "_")

    if parsed["is_healthy"]:
        target = f"{plant_normalized}___healthy"
    else:
        target = f"{plant_normalized}___{disease_normalized}"

    # Buscar coincidencia exacta o parcial
    for class_name in CLASS_NAMES:
        if target.lower() == class_name.lower():
            return class_name
        # Coincidencia parcial
        parts = class_name.split("___")
        if len(parts) == 2:
            if (plant_normalized in parts[0].lower() and
                    disease_normalized in parts[1].lower()):
                return class_name

    return target


class ModelService:
    """
    Servicio para carga y prediccion del modelo de IA.
    Singleton: Carga el modelo una sola vez en memoria.
    Principio SRP: Responsabilidad unica - solo prediccion.

    Prioridad de carga:
    1. MobileNetV2 preentrenado (Hugging Face) - ~99% precision
    2. Modelo .pt personalizado
    3. Modo simulacion
    """

    _instance = None
    _model = None
    _processor = None
    _device = None
    _model_loaded = False
    _model_type = None  # 'mobilenet', 'custom_pt', 'simulation'

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def _get_device(self):
        """Obtiene el dispositivo disponible (CUDA o CPU)."""
        if self._device is None:
            try:
                import torch
                self._device = torch.device(
                    "cuda" if torch.cuda.is_available() else "cpu"
                )
            except ImportError:
                self._device = "cpu"
        return self._device

    def load_model(self) -> None:
        """Carga el modelo en memoria (Singleton)."""
        if self._model_loaded:
            return

        # ----------------------------------------------------------------
        # Estrategia 1: Modelo expandido (fine-tuning con datasets combinados)
        # ----------------------------------------------------------------
        expanded_config = os.path.join(EXPANDED_MODEL_PATH, "config.json")
        if os.path.exists(expanded_config):
            try:
                from transformers import (
                    MobileNetV2ImageProcessor,
                    MobileNetV2ForImageClassification,
                )

                device = self._get_device()

                self._processor = MobileNetV2ImageProcessor.from_pretrained(
                    EXPANDED_MODEL_PATH
                )
                self._model = MobileNetV2ForImageClassification.from_pretrained(
                    EXPANDED_MODEL_PATH
                )
                self._model.to(device)
                self._model.eval()
                self._model_type = "mobilenet"
                self._model_loaded = True

                # Cargar clases desde classes.json
                classes_json = os.path.join(EXPANDED_MODEL_PATH, "classes.json")
                if os.path.exists(classes_json):
                    import json as _json
                    with open(classes_json, "r", encoding="utf-8") as _f:
                        _config = _json.load(_f)
                    global CLASS_NAMES
                    CLASS_NAMES = _config.get("class_names", CLASS_NAMES)
                    print(
                        f"[IA] Modelo EXPANDIDO cargado ({len(CLASS_NAMES)} clases, "
                        f"accuracy: {_config.get('val_accuracy', 'N/A')}%)."
                    )
                return
            except Exception as e:
                print(f"[IA] Error cargando modelo expandido: {e}")

        # ----------------------------------------------------------------
        # Estrategia 2: MobileNetV2 preentrenado (Hugging Face)
        # ----------------------------------------------------------------
        config_path = os.path.join(MODEL_DIR, "config.json")
        if os.path.exists(config_path):
            try:
                from transformers import (
                    MobileNetV2ImageProcessor,
                    MobileNetV2ForImageClassification,
                )

                device = self._get_device()

                self._processor = MobileNetV2ImageProcessor.from_pretrained(
                    MODEL_DIR
                )
                self._model = MobileNetV2ForImageClassification.from_pretrained(
                    MODEL_DIR
                )
                self._model.to(device)
                self._model.eval()
                self._model_type = "mobilenet"
                self._model_loaded = True

                num_classes = len(self._model.config.id2label)
                print(
                    f"[IA] MobileNetV2 preentrenado cargado ({num_classes} clases)."
                )
                print(f"[IA] Precisión reportada: ~99% en PlantVillage.")
                return
            except Exception as e:
                print(f"[IA] Error cargando MobileNetV2: {e}")

        # ----------------------------------------------------------------
        # Estrategia 2: Modelo .pt personalizado
        # ----------------------------------------------------------------
        if os.path.exists(MODEL_PT_PATH):
            try:
                import torch

                device = self._get_device()
                self._model = torch.load(
                    MODEL_PT_PATH,
                    map_location=device,
                    weights_only=False,
                )
                if isinstance(self._model, dict):
                    from .model_service import PlantVillageCNN  # noqa: F811

                    model = PlantVillageCNN(num_classes=38)
                    model.load_state_dict(self._model)
                    self._model = model
                self._model.to(device)
                self._model.eval()
                self._model_type = "custom_pt"
                self._model_loaded = True
                print(f"[IA] Modelo .pt cargado desde: {MODEL_PT_PATH}")
                return
            except Exception as e:
                print(f"[IA] Error cargando modelo .pt: {e}")

        # ----------------------------------------------------------------
        # Estrategia 3: Modo simulacion
        # ----------------------------------------------------------------
        print(
            "[IA] ADVERTENCIA: Sin modelo disponible. "
            "Usando modo simulacion."
        )
        self._model = None
        self._model_type = "simulation"
        self._model_loaded = True

    def preprocess_image(self, image: Image.Image):
        """
        Preprocesa la imagen segun el tipo de modelo cargado.

        Args:
            image: Imagen PIL RGB.

        Returns:
            Tensor procesado listo para el modelo, o la imagen PIL.
        """
        if self._model_type == "mobilenet" and self._processor is not None:
            return self._processor(images=image, return_tensors="pt")
        elif self._model_type == "custom_pt":
            import torch
            from torchvision import transforms

            transform = transforms.Compose([
                transforms.Resize(IMAGE_SIZE),
                transforms.ToTensor(),
                transforms.Normalize(
                    mean=[0.485, 0.456, 0.406],
                    std=[0.229, 0.224, 0.225],
                ),
            ])
            return transform(image).unsqueeze(0)

        return image  # Modo simulacion

    def predict(self, image: Image.Image) -> dict:
        """
        Realiza la prediccion sobre una imagen.

        Args:
            image: Imagen PIL RGB ya validada.

        Returns:
            Dict con plant_name, disease_name, confidence, class_id, treatment.
        """
        self.load_model()

        # ----------------------------------------------------------------
        # Prediccion con MobileNetV2 (Hugging Face)
        # ----------------------------------------------------------------
        if self._model_type == "mobilenet":
            import torch

            device = self._get_device()
            inputs = self.preprocess_image(image)
            inputs = {k: v.to(device) for k, v in inputs.items()}

            with torch.no_grad():
                outputs = self._model(**inputs)
                logits = outputs.logits
                probabilities = torch.nn.functional.softmax(logits, dim=-1)
                confidence, class_idx = torch.max(probabilities, dim=-1)

            class_idx = int(class_idx.item())
            confidence = float(confidence.item())
            label_str = self._model.config.id2label[class_idx]
            parsed = parse_class_name(label_str)
            class_id = get_class_id_from_label(label_str)

        # ----------------------------------------------------------------
        # Prediccion con modelo .pt personalizado
        # ----------------------------------------------------------------
        elif self._model_type == "custom_pt":
            import torch

            device = self._get_device()
            img_tensor = self.preprocess_image(image).to(device)

            with torch.no_grad():
                outputs = self._model(img_tensor)
                probabilities = torch.nn.functional.softmax(outputs, dim=1)
                confidence, class_idx = torch.max(probabilities, 1)

            class_idx = int(class_idx.item())
            confidence = float(confidence.item())
            class_id = CLASS_NAMES[class_idx]
            parsed = parse_class_name(
                class_id.replace("___", " - ").replace("_", " ")
            )
            # Reconstruir parse desde CLASS_NAMES
            parts = class_id.split("___")
            parsed = {
                "plant": parts[0].replace("_", " "),
                "disease": (
                    "Saludable"
                    if "healthy" in class_id.lower()
                    else parts[1].replace("_", " ")
                ),
                "is_healthy": "healthy" in class_id.lower(),
            }

        # ----------------------------------------------------------------
        # Modo simulacion
        # ----------------------------------------------------------------
        else:
            import random

            class_idx = random.randint(0, len(CLASS_NAMES) - 1)
            confidence = round(random.uniform(0.75, 0.99), 4)
            class_id = CLASS_NAMES[class_idx]
            parts = class_id.split("___")
            parsed = {
                "plant": parts[0].replace("_", " "),
                "disease": (
                    "Saludable"
                    if "healthy" in class_id.lower()
                    else parts[1].replace("_", " ")
                ),
                "is_healthy": "healthy" in class_id.lower(),
            }

        treatment = self._get_treatment(parsed["disease"], parsed["is_healthy"])

        return {
            "class_id": class_id,
            "plant_name": parsed["plant"],
            "disease_name": parsed["disease"],
            "is_healthy": parsed["is_healthy"],
            "confidence": confidence,
            "treatment": treatment,
        }

    def _get_treatment(self, disease: str, is_healthy: bool) -> str:
        """Obtiene la recomendacion de tratamiento."""
        if is_healthy:
            return (
                "La planta se encuentra saludable. "
                "Mantenga los cuidados regulares de riego y nutricion."
            )

        treatments = {
            "Early blight": "Aplicar fungicidas a base de cobre. Rotar cultivos y eliminar hojas infectadas.",
            "Early Blight": "Aplicar fungicidas a base de cobre. Rotar cultivos y eliminar hojas infectadas.",
            "Late blight": "Aplicar fungicidas sistemicos. Mejorar drenaje y ventilacion del cultivo.",
            "Late Blight": "Aplicar fungicidas sistemicos. Mejorar drenaje y ventilacion del cultivo.",
            "Bacterial spot": "Usar semillas certificadas. Aplicar productos a base de cobre en etapas tempranas.",
            "Bacterial Spot": "Usar semillas certificadas. Aplicar productos a base de cobre en etapas tempranas.",
            "Septoria leaf spot": "Eliminar hojas afectadas. Aplicar fungicidas y rotar cultivos.",
            "Septoria Leaf Spot": "Eliminar hojas afectadas. Aplicar fungicidas y rotar cultivos.",
            "Leaf Mold": "Mejorar ventilacion. Aplicar fungicidas preventivos y reducir humedad foliar.",
            "Powdery mildew": "Aplicar azufre o bicarbonato de potasio. Mejorar circulacion de aire.",
            "Powdery Mildew": "Aplicar azufre o bicarbonato de potasio. Mejorar circulacion de aire.",
            "Black rot": "Eliminar plantas infectadas. Rotacion de cultivos por 3-4 anos.",
            "Black Rot": "Eliminar plantas infectadas. Rotacion de cultivos por 3-4 anos.",
            "Common rust": "Aplicar fungicidas foliares. Usar variedades resistentes.",
            "Common Rust": "Aplicar fungicidas foliares. Usar variedades resistentes.",
            "Cedar apple rust": "Eliminar cedros cercanos. Aplicar fungicidas en primavera.",
            "Cedar Apple Rust": "Eliminar cedros cercanos. Aplicar fungicidas en primavera.",
            "Apple scab": "Aplicar fungicidas preventivos. Recolectar y destruir hojas caidas.",
            "Apple Scab": "Aplicar fungicidas preventivos. Recolectar y destruir hojas caidas.",
            "Spider mites": "Aplicar acaricidas especificos. Mantener humedad adecuada.",
            "Spider Mites": "Aplicar acaricidas especificos. Mantener humedad adecuada.",
            "Target Spot": "Aplicar fungicidas y rotar cultivos. Evitar riego por aspersion.",
            "Tomato Yellow Leaf Curl Virus": "Controlar mosca blanca. Usar variedades resistentes.",
            "Tomato Mosaic Virus": "Desinfectar herramientas. Eliminar plantas infectadas.",
            "Citrus Greening": "Eliminar arboles infectados. Controlar el psilido asiatico.",
            "Citrus greening": "Eliminar arboles infectados. Controlar el psilido asiatico.",
            "Leaf scorch": "Mejorar riego y drenaje. Aplicar mulch para retener humedad.",
            "Leaf Scorch": "Mejorar riego y drenaje. Aplicar mulch para retener humedad.",
            "Esca (Black Measles)": "Podar partes afectadas. Aplicar fungicidas.",
            "Isariopsis Leaf Spot": "Aplicar fungicidas y eliminar residuos de cultivos.",
            "Cercospora and Gray Leaf Spot": "Aplicar fungicidas protectores. Rotar cultivos.",
            "Northern Leaf Blight": "Usar hibridos resistentes. Aplicar fungicidas foliares.",
        }

        return treatments.get(
            disease,
            "Consultar con un especialista agricola para diagnostico y tratamiento especifico."
        )

    @staticmethod
    def get_supported_plants() -> list:
        """Retorna la lista de plantas soportadas por el modelo."""
        plants_set = set()
        for class_name in CLASS_NAMES:
            plant = class_name.split("___")[0].replace("_", " ")
            plants_set.add(plant)
        return sorted(list(plants_set))