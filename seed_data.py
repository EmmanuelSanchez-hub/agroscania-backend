"""
Seed data para MongoDB - AgroScanIA
Inserta el catálogo completo de plantas y enfermedades de:
- PlantVillage (14 plantas, 38 enfermedades)
- New Plant Diseases (24 plantas, ~80 enfermedades)
- Plant Pathology 2020 (1 planta, 3 enfermedades)
- AI for Agriculture (11 plantas, 11 enfermedades)

Ejecutar una sola vez:
    cd Backend
    python seed_data.py
"""

import sys
import os

# Cargar variables de entorno desde .env
from dotenv import load_dotenv
load_dotenv()

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.connection import DatabaseConnection
from repositories.plants import PlantsRepository
from repositories.diseases import DiseasesRepository


PLANTS = [
    # ── PlantVillage ──
    {"plant_id": "apple", "name": "Manzano", "category": "frutal"},
    {"plant_id": "blueberry", "name": "Arándano", "category": "frutal"},
    {"plant_id": "cherry", "name": "Cerezo", "category": "frutal"},
    {"plant_id": "corn", "name": "Maíz", "category": "cereal"},
    {"plant_id": "grape", "name": "Vid", "category": "frutal"},
    {"plant_id": "orange", "name": "Naranjo", "category": "frutal"},
    {"plant_id": "peach", "name": "Durazno", "category": "frutal"},
    {"plant_id": "pepper_bell", "name": "Pimiento Morrón", "category": "hortaliza"},
    {"plant_id": "potato", "name": "Papa", "category": "tubérculo"},
    {"plant_id": "raspberry", "name": "Frambuesa", "category": "frutal"},
    {"plant_id": "soybean", "name": "Soya", "category": "leguminosa"},
    {"plant_id": "squash", "name": "Calabaza", "category": "hortaliza"},
    {"plant_id": "strawberry", "name": "Fresa", "category": "frutal"},
    {"plant_id": "tomato", "name": "Tomate", "category": "hortaliza"},
    # ── New Plant Diseases Dataset ──
    {"plant_id": "banana", "name": "Banano", "category": "frutal"},
    {"plant_id": "bean", "name": "Frijol", "category": "leguminosa"},
    {"plant_id": "cabbage", "name": "Repollo", "category": "hortaliza"},
    {"plant_id": "carrot", "name": "Zanahoria", "category": "hortaliza"},
    {"plant_id": "cassava", "name": "Yuca", "category": "tubérculo"},
    {"plant_id": "coconut", "name": "Coco", "category": "frutal"},
    {"plant_id": "coffee", "name": "Café", "category": "bebida"},
    {"plant_id": "cucumber", "name": "Pepino", "category": "hortaliza"},
    {"plant_id": "eggplant", "name": "Berenjena", "category": "hortaliza"},
    {"plant_id": "guava", "name": "Guayaba", "category": "frutal"},
    {"plant_id": "lemon", "name": "Limón", "category": "frutal"},
    {"plant_id": "mango", "name": "Mango", "category": "frutal"},
    {"plant_id": "okra", "name": "Okra", "category": "hortaliza"},
    {"plant_id": "onion", "name": "Cebolla", "category": "hortaliza"},
    {"plant_id": "papaya", "name": "Papaya", "category": "frutal"},
    {"plant_id": "rice", "name": "Arroz", "category": "cereal"},
    {"plant_id": "sugarcane", "name": "Caña de Azúcar", "category": "industrial"},
    {"plant_id": "tea", "name": "Té", "category": "bebida"},
    {"plant_id": "wheat", "name": "Trigo", "category": "cereal"},
    {"plant_id": "cotton", "name": "Algodón", "category": "industrial"},
    {"plant_id": "jute", "name": "Yute", "category": "industrial"},
    {"plant_id": "pomegranate", "name": "Granada", "category": "frutal"},
    {"plant_id": "rose", "name": "Rosa", "category": "ornamental"},
    {"plant_id": "sunflower", "name": "Girasol", "category": "oleaginosa"},
    # ── Plant Pathology 2020 ──
    {"plant_id": "apple_pathology", "name": "Manzano (Patología)", "category": "frutal"},
    # ── AI for Agriculture ──
    {"plant_id": "aloe_vera", "name": "Aloe Vera", "category": "medicinal"},
    {"plant_id": "brinjal", "name": "Brinjal", "category": "hortaliza"},
    {"plant_id": "chilli", "name": "Ají/Chile", "category": "especia"},
    {"plant_id": "groundnut", "name": "Maní", "category": "leguminosa"},
    {"plant_id": "jamun", "name": "Jamun", "category": "frutal"},
    {"plant_id": "maize", "name": "Maíz (campo)", "category": "cereal"},
    {"plant_id": "paddy", "name": "Arroz (riego)", "category": "cereal"},
    {"plant_id": "pumpkin", "name": "Calabaza Grande", "category": "hortaliza"},
    {"plant_id": "spinach", "name": "Espinaca", "category": "hortaliza"},
    {"plant_id": "tulsi", "name": "Tulsi", "category": "medicinal"},
    {"plant_id": "watermelon", "name": "Sandía", "category": "frutal"},
]

DISEASES = [
    # ── PlantVillage ──
    {"disease_id": "apple_scab", "plant_id": "apple", "name": "Sarna del Manzano", "severity": "alta"},
    {"disease_id": "apple_black_rot", "plant_id": "apple", "name": "Pudrición Negra", "severity": "alta"},
    {"disease_id": "cedar_apple_rust", "plant_id": "apple", "name": "Roya del Manzano", "severity": "media"},
    {"disease_id": "corn_cercospora", "plant_id": "corn", "name": "Mancha Gris", "severity": "media"},
    {"disease_id": "corn_common_rust", "plant_id": "corn", "name": "Roya Común", "severity": "media"},
    {"disease_id": "corn_nlb", "plant_id": "corn", "name": "Tizón del Norte", "severity": "alta"},
    {"disease_id": "grape_black_rot", "plant_id": "grape", "name": "Pudrición Negra de la Vid", "severity": "alta"},
    {"disease_id": "grape_esca", "plant_id": "grape", "name": "Esca de la Vid", "severity": "alta"},
    {"disease_id": "grape_leaf_blight", "plant_id": "grape", "name": "Quemazón de Hoja", "severity": "media"},
    {"disease_id": "orange_greening", "plant_id": "orange", "name": "Enverdecimiento Cítrico (HLB)", "severity": "alta"},
    {"disease_id": "peach_bacterial_spot", "plant_id": "peach", "name": "Mancha Bacteriana", "severity": "media"},
    {"disease_id": "pepper_bacterial_spot", "plant_id": "pepper_bell", "name": "Mancha Bacteriana", "severity": "media"},
    {"disease_id": "potato_early_blight", "plant_id": "potato", "name": "Tizón Temprano", "severity": "alta"},
    {"disease_id": "potato_late_blight", "plant_id": "potato", "name": "Tizón Tardío", "severity": "alta"},
    {"disease_id": "cherry_powdery_mildew", "plant_id": "cherry", "name": "Oidio del Cerezo", "severity": "media"},
    {"disease_id": "squash_powdery_mildew", "plant_id": "squash", "name": "Oidio de la Calabaza", "severity": "media"},
    {"disease_id": "strawberry_leaf_scorch", "plant_id": "strawberry", "name": "Quemazón Foliar", "severity": "media"},
    {"disease_id": "tomato_bacterial_spot", "plant_id": "tomato", "name": "Mancha Bacteriana", "severity": "media"},
    {"disease_id": "tomato_early_blight", "plant_id": "tomato", "name": "Tizón Temprano", "severity": "alta"},
    {"disease_id": "tomato_late_blight", "plant_id": "tomato", "name": "Tizón Tardío", "severity": "alta"},
    {"disease_id": "tomato_septoria", "plant_id": "tomato", "name": "Mancha por Septoria", "severity": "media"},
    {"disease_id": "tomato_leaf_mold", "plant_id": "tomato", "name": "Moho de la Hoja", "severity": "media"},
    {"disease_id": "tomato_spider_mites", "plant_id": "tomato", "name": "Araña Roja", "severity": "media"},
    {"disease_id": "tomato_target_spot", "plant_id": "tomato", "name": "Mancha Objetivo", "severity": "media"},
    {"disease_id": "tomato_tylcv", "plant_id": "tomato", "name": "Virus del Rizado Amarillo", "severity": "alta"},
    {"disease_id": "tomato_tomv", "plant_id": "tomato", "name": "Virus del Mosaico del Tomate", "severity": "media"},
    # ── New Plant Diseases ──
    {"disease_id": "banana_sigatoka", "plant_id": "banana", "name": "Sigatoka Negra", "severity": "alta"},
    {"disease_id": "banana_panama", "plant_id": "banana", "name": "Marchitez por Fusarium", "severity": "alta"},
    {"disease_id": "banana_bunchy_top", "plant_id": "banana", "name": "Virus del Cogollo Racimoso", "severity": "alta"},
    {"disease_id": "coffee_leaf_rust", "plant_id": "coffee", "name": "Roya del Cafeto", "severity": "alta"},
    {"disease_id": "coffee_berry_borer", "plant_id": "coffee", "name": "Broca del Café", "severity": "alta"},
    {"disease_id": "rice_blast", "plant_id": "rice", "name": "Añublo del Arroz", "severity": "alta"},
    {"disease_id": "rice_bacterial_blight", "plant_id": "rice", "name": "Bacteriosis del Arroz", "severity": "alta"},
    {"disease_id": "rice_brown_spot", "plant_id": "rice", "name": "Mancha Marrón", "severity": "media"},
    {"disease_id": "wheat_rust", "plant_id": "wheat", "name": "Roya del Trigo", "severity": "alta"},
    {"disease_id": "wheat_septoria", "plant_id": "wheat", "name": "Septoria del Trigo", "severity": "media"},
    {"disease_id": "cotton_blight", "plant_id": "cotton", "name": "Bacteriosis del Algodón", "severity": "alta"},
    {"disease_id": "bean_angular_spot", "plant_id": "bean", "name": "Mancha Angular", "severity": "media"},
    {"disease_id": "bean_rust", "plant_id": "bean", "name": "Roya del Frijol", "severity": "media"},
    {"disease_id": "cucumber_mildew", "plant_id": "cucumber", "name": "Mildiu del Pepino", "severity": "alta"},
    {"disease_id": "cabbage_black_rot", "plant_id": "cabbage", "name": "Pudrición Negra del Repollo", "severity": "alta"},
    {"disease_id": "mango_anthracnose", "plant_id": "mango", "name": "Antracnosis del Mango", "severity": "alta"},
    {"disease_id": "sugarcane_red_rot", "plant_id": "sugarcane", "name": "Pudrición Roja", "severity": "alta"},
    {"disease_id": "tea_mosquito", "plant_id": "tea", "name": "Mosquito del Té", "severity": "media"},
    # ── Plant Pathology 2020 ──
    {"disease_id": "apple_rust_path", "plant_id": "apple_pathology", "name": "Roya (Patología 2020)", "severity": "media"},
    {"disease_id": "apple_scab_path", "plant_id": "apple_pathology", "name": "Sarna (Patología 2020)", "severity": "alta"},
    {"disease_id": "apple_frogeye", "plant_id": "apple_pathology", "name": "Mancha Ojo de Rana", "severity": "media"},
    # ── AI for Agriculture ──
    {"disease_id": "aloe_rot", "plant_id": "aloe_vera", "name": "Pudrición del Aloe", "severity": "alta"},
    {"disease_id": "brinjal_spot", "plant_id": "brinjal", "name": "Mancha Foliar de Berenjena", "severity": "media"},
    {"disease_id": "chilli_curl", "plant_id": "chilli", "name": "Rizado Foliar del Chile", "severity": "alta"},
    {"disease_id": "groundnut_spot", "plant_id": "groundnut", "name": "Mancha Temprana del Maní", "severity": "media"},
    {"disease_id": "jamun_mildew", "plant_id": "jamun", "name": "Oidio del Jamun", "severity": "media"},
    {"disease_id": "maize_armyworm", "plant_id": "maize", "name": "Gusano Cogollero", "severity": "alta"},
    {"disease_id": "paddy_blast", "plant_id": "paddy", "name": "Añublo del Arroz Riego", "severity": "alta"},
    {"disease_id": "pumpkin_mosaic", "plant_id": "pumpkin", "name": "Mosaico de la Calabaza", "severity": "media"},
    {"disease_id": "spinach_rust", "plant_id": "spinach", "name": "Roya Blanca de Espinaca", "severity": "media"},
    {"disease_id": "tulsi_mildew", "plant_id": "tulsi", "name": "Oidio del Tulsi", "severity": "media"},
    {"disease_id": "watermelon_mildew", "plant_id": "watermelon", "name": "Mildiu de la Sandía", "severity": "alta"},
]


def seed():
    db = DatabaseConnection()
    db.connect()
    print("[Seed] Conectado a MongoDB\n")

    plants_repo = PlantsRepository()
    diseases_repo = DiseasesRepository()

    pc, dc = 0, 0

    for p in PLANTS:
        if not plants_repo.find_by_plant_id(p["plant_id"]):
            plants_repo.create_plant(p)
            pc += 1

    for d in DISEASES:
        if not diseases_repo.find_by_disease_id(d["disease_id"]):
            diseases_repo.create_disease(d)
            dc += 1

    print(f"[Seed] {pc} plantas insertadas")
    print(f"[Seed] {dc} enfermedades insertadas")
    print(f"[Seed] Completado. Catálogo: {len(PLANTS)} plantas, {len(DISEASES)} enfermedades")


if __name__ == "__main__":
    seed()