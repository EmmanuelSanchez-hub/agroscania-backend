"""
Fine-Tuning expandido de MobileNetV2 con multiples datasets
Datasets: PlantVillage + New Plant Diseases + PlantDoc

Estrategia:
1. Cargar MobileNetV2 preentrenado (Hugging Face)
2. Reemplazar la cabeza de clasificacion con nuevas clases
3. Fine-tuning con datasets combinados
4. Guardar modelo expandido

Datasets usados:
- PlantVillage (Hugging Face) - 54K imagenes, 38 clases
- New Plant Diseases Dataset (Kaggle) - 87K imagenes, 38 plantas
- PlantDoc (Kaggle) - 2.5K imagenes de campo real, 30+ plantas
"""

import os
import sys
import json
import shutil
from datetime import datetime
from pathlib import Path
from collections import Counter

# Agregar Backend al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, Dataset, ConcatDataset
from torchvision import transforms
from PIL import Image
import numpy as np
from datasets import load_dataset
from tqdm import tqdm

# ----------------------------------------------------------------------
# Configuracion
# ----------------------------------------------------------------------
IMG_SIZE = 224
BATCH_SIZE = 16
EPOCHS = 10
LEARNING_RATE = 0.0001  # Mas bajo para fine-tuning
NUM_WORKERS = 0

MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
EXPANDED_MODEL_PATH = os.path.join(MODEL_DIR, "plant_disease_expanded")
DATA_DIR = os.path.join(MODEL_DIR, "data")

# ----------------------------------------------------------------------
# Clases originales PlantVillage (38)
# ----------------------------------------------------------------------
PLANTVILLAGE_CLASSES = [
    "Apple___Apple_scab", "Apple___Black_rot", "Apple___Cedar_apple_rust",
    "Apple___healthy", "Blueberry___healthy", "Cherry___Powdery_mildew",
    "Cherry___healthy", "Corn___Cercospora_leaf_spot", "Corn___Common_rust",
    "Corn___Northern_Leaf_Blight", "Corn___healthy", "Grape___Black_rot",
    "Grape___Esca_(Black_Measles)", "Grape___Leaf_blight", "Grape___healthy",
    "Orange___Haunglongbing_(Citrus_greening)", "Peach___Bacterial_spot",
    "Peach___healthy", "Pepper_bell___Bacterial_spot", "Pepper_bell___healthy",
    "Potato___Early_blight", "Potato___Late_blight", "Potato___healthy",
    "Raspberry___healthy", "Soybean___healthy", "Squash___Powdery_mildew",
    "Strawberry___Leaf_scorch", "Strawberry___healthy",
    "Tomato___Bacterial_spot", "Tomato___Early_blight", "Tomato___Late_blight",
    "Tomato___Leaf_Mold", "Tomato___Septoria_leaf_spot",
    "Tomato___Spider_mites", "Tomato___Target_Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus", "Tomato___Tomato_mosaic_virus",
    "Tomato___healthy",
]

# ----------------------------------------------------------------------
# Clases adicionales: New Plant Diseases Dataset (38 plantas, ~87K img)
# Estas son las plantas que NO estan en PlantVillage
# ----------------------------------------------------------------------
NEW_PLANTS = {
    "Banana": ["healthy", "Black_Sigatoka", "Panama_Wilt", "Bunchy_Top"],
    "Bean": ["healthy", "Angular_Leaf_Spot", "Bean_Rust"],
    "Cabbage": ["healthy", "Black_Rot", "Downy_Mildew"],
    "Carrot": ["healthy", "Alternaria_Leaf_Blight"],
    "Cassava": ["healthy", "Cassava_Mosaic_Disease", "Cassava_Brown_Streak_Disease",
                "Cassava_Green_Mite", "Cassava_Mealybug"],
    "Coconut": ["healthy", "Caterpillar_Infestation", "Weligama_Coconut_Leaf_Wilt"],
    "Coffee": ["healthy", "Coffee_Leaf_Rust", "Coffee_Berry_Borer"],
    "Cucumber": ["healthy", "Downy_Mildew", "Powdery_Mildew", "Anthracnose"],
    "Eggplant": ["healthy", "Alternaria_Leaf_Spot", "Little_Leaf_Disease"],
    "Guava": ["healthy", "Guava_Wilt", "Guava_Anthracnose"],
    "Lemon": ["healthy", "Lemon_Canker", "Citrus_Greening"],
    "Mango": ["healthy", "Anthracnose", "Powdery_Mildew", "Gall_Midge"],
    "Okra": ["healthy", "Yellow_Vein_Mosaic", "Powdery_Mildew"],
    "Onion": ["healthy", "Purple_Blotch", "Downy_Mildew"],
    "Papaya": ["healthy", "Papaya_Ringspot", "Powdery_Mildew"],
    "Rice": ["healthy", "Rice_Blast", "Bacterial_Blight", "Brown_Spot"],
    "Sugarcane": ["healthy", "Red_Rot", "Smut"],
    "Tea": ["healthy", "Tea_Mosquito_Bug", "Red_Spider_Mite", "Brown_Blight"],
    "Wheat": ["healthy", "Wheat_Rust", "Powdery_Mildew", "Septoria"],
    "Cotton": ["healthy", "Bacterial_Blight", "Cotton_Aphid"],
    "Jute": ["healthy", "Jute_Yellow_Mosaic"],
    "Pomegranate": ["healthy", "Pomegranate_Bacterial_Blight"],
    "Rose": ["healthy", "Rose_Powdery_Mildew", "Black_Spot"],
    "Sunflower": ["healthy", "Downy_Mildew", "Sunflower_Rust"],
}

# ----------------------------------------------------------------------
# Construir todas las clases finales
# ----------------------------------------------------------------------
def build_all_classes():
    """
    Construye la lista completa de clases fusionando PlantVillage, New Plants, y PlantDoc.
    """
    all_classes = list(PLANTVILLAGE_CLASSES)

    # Agregar nuevas plantas con sus enfermedades
    for plant, diseases in NEW_PLANTS.items():
        for disease in diseases:
            class_name = f"{plant}___{disease}"
            if class_name not in all_classes:
                all_classes.append(class_name)

    # PlantDoc clases adicionales (imagenes de campo real)
    plantdoc_extras = [
        "Aloe_Vera___healthy", "Aloe_Vera___Rot",
        "Brinjal___healthy", "Brinjal___Cercospora_Leaf_Spot",
        "Chilli___healthy", "Chilli___Leaf_Curl",
        "Groundnut___healthy", "Groundnut___Early_Leaf_Spot",
        "Jamun___healthy", "Jamun___Powdery_Mildew",
        "Maize___healthy", "Maize___Fall_Armyworm",
        "Paddy___healthy", "Paddy___Blast",
        "Pumpkin___healthy", "Pumpkin___Mosaic",
        "Spinach___healthy", "Spinach___White_Rust",
        "Tulsi___healthy", "Tulsi___Powdery_Mildew",
        "Watermelon___healthy", "Watermelon___Downy_Mildew",
    ]
    for class_name in plantdoc_extras:
        if class_name not in all_classes:
            all_classes.append(class_name)

    return sorted(all_classes)


ALL_CLASSES = build_all_classes()
NUM_CLASSES = len(ALL_CLASSES)

print(f"Total de clases combinadas: {NUM_CLASSES}")
print(f"  PlantVillage: {len(PLANTVILLAGE_CLASSES)}")
print(f"  Nuevas plantas: {sum(len(v) for v in NEW_PLANTS.values())}")
print(f"  PlantDoc extras: {NUM_CLASSES - len(PLANTVILLAGE_CLASSES) - sum(len(v) for v in NEW_PLANTS.values())}")

# Indice global clase -> label
CLASS_TO_IDX = {name: i for i, name in enumerate(ALL_CLASSES)}
IDX_TO_CLASS = {i: name for i, name in enumerate(ALL_CLASSES)}


# ----------------------------------------------------------------------
# Transformaciones
# ----------------------------------------------------------------------
train_transform = transforms.Compose([
    transforms.Resize((IMG_SIZE, IMG_SIZE)),
    transforms.RandomHorizontalFlip(p=0.5),
    transforms.RandomRotation(degrees=20),
    transforms.ColorJitter(brightness=0.15, contrast=0.15, saturation=0.15),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])

val_transform = transforms.Compose([
    transforms.Resize((IMG_SIZE, IMG_SIZE)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])


# ----------------------------------------------------------------------
# Dataset: PlantVillage via Hugging Face
# ----------------------------------------------------------------------
class PlantVillageDataset(Dataset):
    """Wrapper para el dataset PlantVillage de Hugging Face."""

    def __init__(self, split="train", transform_fn=None):
        self.dataset = load_dataset("mohanty/PlantVillage", "default", split=split)
        self.transform = transform_fn or val_transform

        # Inspeccionar la primera fila para detectar nombres de columnas reales
        sample = self.dataset[0]
        available_keys = list(sample.keys())
        print(f"    [PlantVillage] Columnas detectadas: {available_keys}")

        # Detectar columna de imagen
        self._img_key = None
        for key in ["image", "images", "img", "pixel_values", "input"]:
            if key in sample:
                self._img_key = key
                break
        if self._img_key is None:
            self._img_key = available_keys[0]
            print(f"    [PlantVillage] ADVERTENCIA: usando '{self._img_key}' como columna de imagen")

        # Detectar columna de etiqueta
        self._label_key = None
        for key in ["labels", "label", "category", "class"]:
            if key in sample and isinstance(sample[key], (int, float)):
                self._label_key = key
                break
        if self._label_key is None:
            # Si las etiquetas no son numericas, mapear nombres a indices
            self._label_key = available_keys[-1]  # asumir la ultima columna
            print(f"    [PlantVillage] ADVERTENCIA: usando '{self._label_key}' como columna de etiqueta")

    def __len__(self):
        return len(self.dataset)

    def __getitem__(self, idx):
        item = self.dataset[idx]
        # Obtener imagen
        img_data = item[self._img_key]
        if hasattr(img_data, "convert"):
            image = img_data.convert("RGB")
        elif isinstance(img_data, dict) and "path" in img_data:
            image = Image.open(img_data["path"]).convert("RGB")
        else:
            image = Image.new("RGB", (IMG_SIZE, IMG_SIZE))
        # Obtener etiqueta
        label = item[self._label_key]
        if isinstance(label, list):
            label = label[0] if label else 0
        if isinstance(label, str):
            # Intentar mapear nombre de clase a indice
            label = CLASS_TO_IDX.get(label, 0)
        label = int(label)
        class_id = PLANTVILLAGE_CLASSES[label] if label < len(PLANTVILLAGE_CLASSES) else PLANTVILLAGE_CLASSES[0]
        global_label = CLASS_TO_IDX.get(class_id, label)
        return self.transform(image), global_label


# ----------------------------------------------------------------------
# Dataset: Kaggle New Plant Diseases
# ----------------------------------------------------------------------
class NewPlantDiseasesDataset(Dataset):
    """
    Dataset para New Plant Diseases Dataset de Kaggle.
    
    Estructura esperada:
        data/
            New Plant Diseases Dataset(Augmented)/
                train/
                    PlantName__Disease/
                        image1.jpg
                        image2.jpg
                valid/
                    PlantName__Disease/
                        image1.jpg
    """

    def __init__(self, root_dir, split="train", transform_fn=None):
        self.root_dir = os.path.join(root_dir, split)
        self.transform = transform_fn or val_transform
        self.samples = []
        self.classes = set()

        if not os.path.exists(self.root_dir):
            print(f"[AVISO] Directorio no encontrado: {self.root_dir}")
            print("  Descarga el dataset de Kaggle:")
            print("  https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset")
            return

        # Escanear carpetas: cada subcarpeta es una clase
        for class_folder in sorted(os.listdir(self.root_dir)):
            class_path = os.path.join(self.root_dir, class_folder)
            if not os.path.isdir(class_path):
                continue

            # Normalizar nombre: "Apple___Apple_scab" o "Apple Apple scab"
            class_name = class_folder.replace(" ", "_").replace("__", "___")
            # Asegurar formato Planta___Enfermedad
            if "___" not in class_name and "__" in class_name:
                class_name = class_name.replace("__", "___")

            global_label = CLASS_TO_IDX.get(class_name)
            if global_label is None:
                # Intentar construir el class_id
                parts = class_name.split("___")
                if len(parts) == 2:
                    # Buscar coincidencia parcial
                    for cls_name, cls_idx in CLASS_TO_IDX.items():
                        cls_parts = cls_name.split("___")
                        if (len(cls_parts) == 2 and
                            parts[0].lower() in cls_parts[0].lower() and
                            parts[1].lower() in cls_parts[1].lower()):
                            global_label = cls_idx
                            class_name = cls_name
                            break

                if global_label is None:
                    # Si no existe, agregar como nueva clase
                    print(f"[NUEVA CLASE] {class_name}")
                    # No podemos agregar clases dinamicamente en este punto
                    continue

            for img_file in os.listdir(class_path):
                if img_file.lower().endswith(('.jpg', '.jpeg', '.png', '.JPG', '.PNG')):
                    self.samples.append((
                        os.path.join(class_path, img_file),
                        global_label,
                        class_name,
                    ))
                    self.classes.add(class_name)

        print(f"  New Plant Diseases [{split}]: {len(self.samples)} imagenes, "
              f"{len(self.classes)} clases")

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        img_path, label, _ = self.samples[idx]
        try:
            image = Image.open(img_path).convert("RGB")
        except Exception:
            image = Image.new("RGB", (IMG_SIZE, IMG_SIZE), (0, 128, 0))
        return self.transform(image), label


# ----------------------------------------------------------------------
# Dataset: PlantDoc
# ----------------------------------------------------------------------
class PlantDocDataset(Dataset):
    """
    Dataset para PlantDoc de Kaggle.

    Estructura esperada:
        data/
            PlantDoc-Dataset/
                train/
                    PlantName/
                        image1.jpg
                test/
                    PlantName/
                        image1.jpg
    """

    def __init__(self, root_dir, split="train", transform_fn=None):
        self.root_dir = os.path.join(root_dir, split)
        self.transform = transform_fn or val_transform
        self.samples = []
        self.classes = set()

        if not os.path.exists(self.root_dir):
            print(f"[AVISO] PlantDoc no encontrado en: {self.root_dir}")
            print("  Descarga el dataset de Kaggle:")
            print("  https://www.kaggle.com/datasets/rashikrahmanpritom/plantdoc-dataset")
            return

        for plant_folder in sorted(os.listdir(self.root_dir)):
            plant_path = os.path.join(self.root_dir, plant_folder)
            if not os.path.isdir(plant_path):
                continue

            for img_file in os.listdir(plant_path):
                if not img_file.lower().endswith(('.jpg', '.jpeg', '.png', '.JPG', '.PNG')):
                    continue

                img_full_path = os.path.join(plant_path, img_file)

                # PlantDoc usa nombres como: "Apple Scab Leaf 200.JPG"
                # Intentar parsear planta y enfermedad del nombre del archivo
                plant_name = plant_folder.replace(" ", "_")
                disease = "healthy"

                filename_lower = img_file.lower()
                disease_keywords = {
                    "scab": "Scab",
                    "rust": "Rust",
                    "blight": "Blight",
                    "spot": "Leaf_Spot",
                    "mildew": "Powdery_Mildew",
                    "mold": "Leaf_Mold",
                    "rot": "Rot",
                    "curl": "Leaf_Curl",
                    "mosaic": "Mosaic",
                    "canker": "Canker",
                    "wilt": "Wilt",
                    "armyworm": "Fall_Armyworm",
                    "blast": "Blast",
                    "anthracnose": "Anthracnose",
                    "greening": "Citrus_Greening",
                }

                for keyword, disease_name in disease_keywords.items():
                    if keyword in filename_lower:
                        disease = disease_name
                        break

                class_name = f"{plant_name}___{disease}"
                global_label = CLASS_TO_IDX.get(class_name)

                if global_label is None:
                    # Buscar coincidencia parcial
                    for cls_name, cls_idx in CLASS_TO_IDX.items():
                        if plant_name.lower() in cls_name.lower() and disease.lower() in cls_name.lower():
                            global_label = cls_idx
                            class_name = cls_name
                            break

                if global_label is None:
                    continue

                self.samples.append((img_full_path, global_label, class_name))
                self.classes.add(class_name)

        print(f"  PlantDoc [{split}]: {len(self.samples)} imagenes, "
              f"{len(self.classes)} clases")

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        img_path, label, _ = self.samples[idx]
        try:
            image = Image.open(img_path).convert("RGB")
        except Exception:
            image = Image.new("RGB", (IMG_SIZE, IMG_SIZE), (0, 128, 0))
        return self.transform(image), label


# ----------------------------------------------------------------------
# Fine-tuning con MobileNetV2
# ----------------------------------------------------------------------
def create_model():
    """Crea MobileNetV2 con cabeza de clasificacion expandida."""
    from transformers import MobileNetV2ForImageClassification, MobileNetV2Config

    config = MobileNetV2Config.from_pretrained("google/mobilenet_v2_1.0_224")
    config.num_labels = NUM_CLASSES
    config.id2label = IDX_TO_CLASS
    config.label2id = CLASS_TO_IDX

    model = MobileNetV2ForImageClassification.from_pretrained(
        "google/mobilenet_v2_1.0_224",
        config=config,
        ignore_mismatched_sizes=True,
    )
    return model


def train_epoch(model, loader, criterion, optimizer, device, epoch):
    model.train()
    running_loss = 0.0
    correct = 0
    total = 0

    pbar = tqdm(loader, desc=f"Epoca {epoch} [Train]")
    for images, labels in pbar:
        images, labels = images.to(device), labels.to(device)

        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs.logits, labels)
        loss.backward()
        optimizer.step()

        running_loss += loss.item()
        _, predicted = torch.max(outputs.logits, 1)
        total += labels.size(0)
        correct += (predicted == labels).sum().item()
        pbar.set_postfix(loss=f"{loss.item():.4f}", acc=f"{100.0*correct/total:.1f}%")

    return running_loss / len(loader), 100.0 * correct / total


def validate(model, loader, criterion, device):
    model.eval()
    running_loss = 0.0
    correct = 0
    total = 0

    with torch.no_grad():
        pbar = tqdm(loader, desc="[Validacion]")
        for images, labels in pbar:
            images, labels = images.to(device), labels.to(device)
            outputs = model(images)
            loss = criterion(outputs.logits, labels)

            running_loss += loss.item()
            _, predicted = torch.max(outputs.logits, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()
            pbar.set_postfix(loss=f"{loss.item():.4f}", acc=f"{100.0*correct/total:.1f}%")

    return running_loss / len(loader), 100.0 * correct / total


# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------
def main():
    print("=" * 70)
    print("  AgroScanIA - Fine-Tuning Expandido con Multiples Datasets")
    print(f"  Inicio: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    print(f"\n  Total de clases: {NUM_CLASSES}")
    print(f"  Clases originales (PlantVillage): {len(PLANTVILLAGE_CLASSES)}")
    print(f"  Nuevas clases agregadas: {NUM_CLASSES - len(PLANTVILLAGE_CLASSES)}")

    # ----------------------------------------------------------------
    # Configurar dispositivo
    # ----------------------------------------------------------------
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"\n[Dispositivo] {device}")
    if device.type == "cuda":
        print(f"[GPU] {torch.cuda.get_device_name(0)}")

    # ----------------------------------------------------------------
    # Cargar datasets
    # ----------------------------------------------------------------
    print("\n[Datasets] Cargando datos...")

    datasets = []

    # PlantVillage (siempre disponible via Hugging Face)
    print("\n  PlantVillage:")
    try:
        pv_train = PlantVillageDataset("train", train_transform)
        pv_val = PlantVillageDataset("test", val_transform)
        print(f"    Train: {len(pv_train)} imagenes")
        print(f"    Val:   {len(pv_val)} imagenes")
        datasets.append(pv_train)
    except Exception as e:
        print(f"    [ERROR] {e}")
        pv_val = None

    # New Plant Diseases Dataset
    new_plants_path = os.path.join(DATA_DIR, "New Plant Diseases Dataset(Augmented)")
    print("\n  New Plant Diseases Dataset:")
    npd_train = NewPlantDiseasesDataset(new_plants_path, "train", train_transform)
    npd_val = NewPlantDiseasesDataset(new_plants_path, "valid", val_transform)
    if len(npd_train) > 0:
        datasets.append(npd_train)

    # PlantDoc
    plantdoc_path = os.path.join(DATA_DIR, "PlantDoc-Dataset")
    print("\n  PlantDoc:")
    pd_train = PlantDocDataset(plantdoc_path, "train", train_transform)
    pd_val = PlantDocDataset(plantdoc_path, "test", val_transform)
    if len(pd_train) > 0:
        datasets.append(pd_train)

    # Unir todos los datasets de entrenamiento
    if len(datasets) == 0:
        print("\n[ERROR] No se encontraron datasets para entrenar.")
        print("Descarga los datasets de Kaggle:")
        print("  1. https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset")
        print("  2. https://www.kaggle.com/datasets/rashikrahmanpritom/plantdoc-dataset")
        print("  Guarda en: Backend/model/data/")
        return

    train_dataset = ConcatDataset(datasets)
    print(f"\n  Total train combinado: {len(train_dataset)} imagenes")

    # ----------------------------------------------------------------
    # DataLoaders
    # ----------------------------------------------------------------
    train_loader = DataLoader(
        train_dataset, batch_size=BATCH_SIZE, shuffle=True,
        num_workers=NUM_WORKERS, pin_memory=(device.type == "cuda"),
    )

    val_loaders = []
    if pv_val and len(pv_val) > 0:
        val_loaders.append(("PlantVillage", DataLoader(
            pv_val, batch_size=BATCH_SIZE, shuffle=False,
            num_workers=NUM_WORKERS, pin_memory=(device.type == "cuda"),
        )))

    # ----------------------------------------------------------------
    # Crear modelo
    # ----------------------------------------------------------------
    print("\n[Modelo] Cargando MobileNetV2 preentrenado...")
    model = create_model().to(device)
    total_params = sum(p.numel() for p in model.parameters())
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    print(f"  Parametros totales: {total_params:,}")
    print(f"  Parametros entrenables: {trainable_params:,}")

    # ----------------------------------------------------------------
    # Congelar capas base (opcional: solo entrenar la cabeza primero)
    # ----------------------------------------------------------------
    print("\n[Estrategia] Fase 1: Entrenar solo cabeza de clasificacion")
    for name, param in model.named_parameters():
        if "classifier" not in name:
            param.requires_grad = False

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(filter(lambda p: p.requires_grad, model.parameters()), lr=0.001)

    for epoch in range(1, 4):
        train_loss, train_acc = train_epoch(model, train_loader, criterion, optimizer, device, epoch)
        print(f"  Epoca {epoch} - Loss: {train_loss:.4f}, Acc: {train_acc:.2f}%")

    # ----------------------------------------------------------------
    # Fase 2: Fine-tuning completo
    # ----------------------------------------------------------------
    print("\n[Estrategia] Fase 2: Fine-tuning completo (descongelar todo)")
    for param in model.parameters():
        param.requires_grad = True

    optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE)
    scheduler = optim.lr_scheduler.ReduceLROnPlateau(
        optimizer, mode="min", factor=0.5, patience=2
    )

    best_val_acc = 0.0
    for epoch in range(1, EPOCHS + 1):
        train_loss, train_acc = train_epoch(model, train_loader, criterion, optimizer, device, epoch)

        print(f"\n  Epoca {epoch}:")
        print(f"    Train Loss: {train_loss:.4f}, Train Acc: {train_acc:.2f}%")

        # Validar
        for val_name, val_loader in val_loaders:
            val_loss, val_acc = validate(model, val_loader, criterion, device)
            print(f"    Val ({val_name}) Loss: {val_loss:.4f}, Acc: {val_acc:.2f}%")

            if val_acc > best_val_acc:
                best_val_acc = val_acc
                model.save_pretrained(EXPANDED_MODEL_PATH)
                # Guardar config
                config = {
                    "num_classes": NUM_CLASSES,
                    "class_names": ALL_CLASSES,
                    "class_to_idx": CLASS_TO_IDX,
                    "created_at": datetime.now().isoformat(),
                    "val_accuracy": val_acc,
                }
                with open(os.path.join(EXPANDED_MODEL_PATH, "classes.json"), "w") as f:
                    json.dump(config, f, indent=2, ensure_ascii=False)
                print(f"    [SAVE] Mejor modelo guardado (Acc: {val_acc:.2f}%)")

        scheduler.step(val_loss if val_loss > 0 else train_loss)

    # ----------------------------------------------------------------
    # Resultados
    # ----------------------------------------------------------------
    print("\n" + "=" * 70)
    print("  FINE-TUNING COMPLETADO")
    print("=" * 70)
    print(f"  Mejor Accuracy: {best_val_acc:.2f}%")
    print(f"  Modelo guardado en: {EXPANDED_MODEL_PATH}")
    print(f"  Clases totales: {NUM_CLASSES}")
    print(f"  Finalizado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()