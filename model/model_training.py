"""
Entrenamiento del modelo PlantVillage CNN con PyTorch

Dataset: PlantVillage via Hugging Face Hub
Fuente: https://huggingface.co/datasets/mohanty/PlantVillage

El dataset proporciona splits 80/20 predefinidos que respetan
el agrupamiento por hoja para prevenir data leakage.

Dataset: ~54,000 imagenes, 38 clases (plantas + enfermedades)
"""

import os
import sys
from datetime import datetime

# Agregar el directorio Backend al path para importar configuraciones
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import transforms
from datasets import load_dataset


# ----------------------------------------------------------------------
# Configuracion
# ----------------------------------------------------------------------
IMG_SIZE = 224
BATCH_SIZE = 32
EPOCHS = 15
LEARNING_RATE = 0.001
NUM_CLASSES = 38
MODEL_SAVE_PATH = os.path.join(os.path.dirname(__file__), "plant_disease_model.pt")

# ----------------------------------------------------------------------
# Nombres de clases (orden alfabetico del dataset PlantVillage)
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


# ----------------------------------------------------------------------
# Arquitectura CNN
# ----------------------------------------------------------------------
class PlantVillageCNN(nn.Module):
    """
    CNN para clasificacion de plantas y enfermedades.
    Arquitectura: 4 capas convolucionales + clasificador denso.
    """

    def __init__(self, num_classes=38):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 32, kernel_size=3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),

            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),

            nn.Conv2d(64, 128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),

            nn.Conv2d(128, 256, kernel_size=3, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
        )
        self.classifier = nn.Sequential(
            nn.AdaptiveAvgPool2d((1, 1)),
            nn.Flatten(),
            nn.Linear(256, 128),
            nn.ReLU(),
            nn.Dropout(0.5),
            nn.Linear(128, num_classes),
        )

    def forward(self, x):
        x = self.features(x)
        x = self.classifier(x)
        return x


# ----------------------------------------------------------------------
# Transformaciones de datos
# ----------------------------------------------------------------------
train_transform = transforms.Compose([
    transforms.Resize((IMG_SIZE, IMG_SIZE)),
    transforms.RandomHorizontalFlip(p=0.5),
    transforms.RandomRotation(degrees=15),
    transforms.ColorJitter(brightness=0.1, contrast=0.1, saturation=0.1),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])

val_transform = transforms.Compose([
    transforms.Resize((IMG_SIZE, IMG_SIZE)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])


# ----------------------------------------------------------------------
# Funcion de transformacion para el dataset de Hugging Face
# ----------------------------------------------------------------------
def transform_batch(batch, transform_fn):
    """Aplica transformaciones a un batch de imagenes PIL."""
    images = [transform_fn(img.convert("RGB")) for img in batch["image"]]
    labels = batch["label"]
    return {"image": torch.stack(images), "label": torch.tensor(labels)}


# ----------------------------------------------------------------------
# Collate function para DataLoader
# ----------------------------------------------------------------------
def train_collate_fn(batch):
    images = [train_transform(item["image"].convert("RGB")) for item in batch]
    labels = [item["label"] for item in batch]
    return torch.stack(images), torch.tensor(labels)


def val_collate_fn(batch):
    images = [val_transform(item["image"].convert("RGB")) for item in batch]
    labels = [item["label"] for item in batch]
    return torch.stack(images), torch.tensor(labels)


# ----------------------------------------------------------------------
# Funciones de entrenamiento
# ----------------------------------------------------------------------
def train_epoch(model, loader, criterion, optimizer, device):
    """Entrena una epoca completa."""
    model.train()
    running_loss = 0.0
    correct = 0
    total = 0

    for batch_idx, (images, labels) in enumerate(loader):
        images, labels = images.to(device), labels.to(device)

        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()

        running_loss += loss.item()
        _, predicted = torch.max(outputs, 1)
        total += labels.size(0)
        correct += (predicted == labels).sum().item()

        if batch_idx % 50 == 0:
            print(
                f"  Batch {batch_idx}/{len(loader)} | "
                f"Loss: {loss.item():.4f} | "
                f"Acc: {100.0 * correct / total:.2f}%"
            )

    epoch_loss = running_loss / len(loader)
    epoch_acc = 100.0 * correct / total
    return epoch_loss, epoch_acc


def validate(model, loader, criterion, device):
    """Evalua el modelo en el conjunto de validacion."""
    model.eval()
    running_loss = 0.0
    correct = 0
    total = 0

    with torch.no_grad():
        for images, labels in loader:
            images, labels = images.to(device), labels.to(device)
            outputs = model(images)
            loss = criterion(outputs, labels)

            running_loss += loss.item()
            _, predicted = torch.max(outputs, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()

    val_loss = running_loss / len(loader)
    val_acc = 100.0 * correct / total
    return val_loss, val_acc


# ----------------------------------------------------------------------
# Entrenamiento principal
# ----------------------------------------------------------------------
def main():
    print("=" * 60)
    print("  AgroScanIA - Entrenamiento PlantVillage CNN")
    print(f"  Inicio: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

    # ----------------------------------------------------------------
    # 1. Configurar dispositivo
    # ----------------------------------------------------------------
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"\n[INFO] Dispositivo: {device}")
    if device.type == "cuda":
        print(f"[INFO] GPU: {torch.cuda.get_device_name(0)}")

    # ----------------------------------------------------------------
    # 2. Cargar dataset desde Hugging Face
    #    PlantVillage tiene split 80/20 predefinido
    #    que respeta el agrupamiento por hoja
    # ----------------------------------------------------------------
    print("\n[INFO] Cargando dataset PlantVillage desde Hugging Face...")
    print("  (Esto puede tomar varios minutos la primera vez)")

    try:
        dataset = load_dataset("mohanty/PlantVillage")
        print(f"[OK] Dataset cargado correctamente.")
        print(f"  Train: {len(dataset['train'])} imagenes")
        print(f"  Test:  {len(dataset['test'])} imagenes")
    except Exception as e:
        print(f"[ERROR] No se pudo cargar el dataset: {e}")
        print("  Verifica tu conexion a internet.")
        print("  Alternativa: descarga manual desde Kaggle.")
        return

    # ----------------------------------------------------------------
    # 3. Crear DataLoaders
    # ----------------------------------------------------------------
    print("\n[INFO] Preparando DataLoaders...")

    train_loader = DataLoader(
        dataset["train"],
        batch_size=BATCH_SIZE,
        shuffle=True,
        num_workers=0,  # 0 para evitar problemas en Windows
        collate_fn=train_collate_fn,
        pin_memory=True if device.type == "cuda" else False,
    )

    val_loader = DataLoader(
        dataset["test"],
        batch_size=BATCH_SIZE,
        shuffle=False,
        num_workers=0,
        collate_fn=val_collate_fn,
        pin_memory=True if device.type == "cuda" else False,
    )

    print(f"  Train batches: {len(train_loader)}")
    print(f"  Val batches:   {len(val_loader)}")

    # ----------------------------------------------------------------
    # 4. Inicializar modelo
    # ----------------------------------------------------------------
    print("\n[INFO] Inicializando modelo...")
    model = PlantVillageCNN(num_classes=NUM_CLASSES).to(device)
    total_params = sum(p.numel() for p in model.parameters())
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    print(f"  Parametros totales: {total_params:,}")
    print(f"  Parametros entrenables: {trainable_params:,}")

    # ----------------------------------------------------------------
    # 5. Configurar loss y optimizador
    # ----------------------------------------------------------------
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE)
    scheduler = optim.lr_scheduler.ReduceLROnPlateau(
        optimizer, mode="min", factor=0.5, patience=3, verbose=True
    )

    # ----------------------------------------------------------------
    # 6. Loop de entrenamiento
    # ----------------------------------------------------------------
    print("\n" + "=" * 60)
    print("  INICIANDO ENTRENAMIENTO")
    print("=" * 60)

    best_val_acc = 0.0
    history = {"train_loss": [], "train_acc": [], "val_loss": [], "val_acc": []}

    for epoch in range(1, EPOCHS + 1):
        print(f"\n--- Epoca {epoch}/{EPOCHS} ---")

        # Entrenar
        train_loss, train_acc = train_epoch(
            model, train_loader, criterion, optimizer, device
        )

        # Validar
        val_loss, val_acc = validate(model, val_loader, criterion, device)

        # Scheduler step
        scheduler.step(val_loss)

        # Guardar historial
        history["train_loss"].append(train_loss)
        history["train_acc"].append(train_acc)
        history["val_loss"].append(val_loss)
        history["val_acc"].append(val_acc)

        print(
            f"  Train Loss: {train_loss:.4f} | Train Acc: {train_acc:.2f}%"
        )
        print(
            f"  Val Loss:   {val_loss:.4f} | Val Acc:   {val_acc:.2f}%"
        )

        # Guardar mejor modelo
        if val_acc > best_val_acc:
            best_val_acc = val_acc
            torch.save(
                {
                    "epoch": epoch,
                    "model_state_dict": model.state_dict(),
                    "optimizer_state_dict": optimizer.state_dict(),
                    "val_acc": val_acc,
                    "val_loss": val_loss,
                    "class_names": CLASS_NAMES,
                },
                MODEL_SAVE_PATH,
            )
            print(f"  [SAVE] Mejor modelo guardado (Val Acc: {val_acc:.2f}%)")

    # ----------------------------------------------------------------
    # 7. Resultados finales
    # ----------------------------------------------------------------
    print("\n" + "=" * 60)
    print("  ENTRENAMIENTO COMPLETADO")
    print("=" * 60)
    print(f"  Mejor Accuracy (Validacion): {best_val_acc:.2f}%")
    print(f"  Modelo guardado en: {MODEL_SAVE_PATH}")
    print(f"  Finalizado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Mostrar resumen de epocas
    print("\n  Resumen por epoca:")
    print(f"  {'Epoca':<8}{'Train Loss':<14}{'Train Acc':<12}{'Val Loss':<14}{'Val Acc':<12}")
    print("  " + "-" * 60)
    for i in range(len(history["train_loss"])):
        print(
            f"  {i+1:<8}"
            f"{history['train_loss'][i]:<14.4f}"
            f"{history['train_acc'][i]:<12.2f}%"
            f"{history['val_loss'][i]:<14.4f}"
            f"{history['val_acc'][i]:<12.2f}%"
        )


if __name__ == "__main__":
    main()