"""
Informacion de Enfermedades y Tratamientos
Principio SRP: Solo maneja el catalogo de informacion de enfermedades
"""


class DiseaseInfo:
    """
    Clase estatica con informacion detallada de enfermedades agricolas.
    Principio SRP: Responsabilidad unica - catalogo de enfermedades.
    Principio OCP: Facil de extender agregando nuevas entradas al diccionario.
    """

    # Catalogo de enfermedades por clase del modelo PlantVillage
    DISEASE_CATALOG = {
        "Tomato___Bacterial_spot": {
            "disease_id": "bacterial_spot_tomato",
            "plant_id": "tomato",
            "name": "Mancha Bacteriana",
            "description": (
                "Enfermedad causada por la bacteria Xanthomonas campestris pv. "
                "vesicatoria. Produce manchas necroticas en hojas, tallos y frutos."
            ),
            "severity": "media",
            "treatment": (
                "1. Usar semillas certificadas libres de patogenos.\n"
                "2. Aplicar productos a base de cobre en etapas tempranas.\n"
                "3. Rotar cultivos cada 2-3 anos.\n"
                "4. Evitar riego por aspersion para reducir humedad foliar.\n"
                "5. Eliminar residuos de cultivos infectados."
            ),
            "prevention": [
                "Usar variedades resistentes",
                "Mantener buen drenaje del suelo",
                "Evitar trabajar con plantas mojadas",
                "Desinfectar herramientas de poda",
            ],
        },
        "Tomato___Early_blight": {
            "disease_id": "early_blight_tomato",
            "plant_id": "tomato",
            "name": "Tizon Temprano",
            "description": (
                "Enfermedad fungica causada por Alternaria solani. "
                "Produce manchas circulares concentricas en hojas inferiores "
                "que avanzan hacia arriba."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas a base de clorotalonil o mancozeb.\n"
                "2. Rotar cultivos por al menos 2 anos.\n"
                "3. Eliminar hojas infectadas del campo.\n"
                "4. Usar mulch para prevenir salpicaduras del suelo.\n"
                "5. Mantener adecuada nutricion de la planta."
            ),
            "prevention": [
                "Rotacion de cultivos",
                "Eliminar residuos de cosecha",
                "Evitar riego por aspersion",
                "Aplicar fungicidas preventivos",
            ],
        },
        "Tomato___Late_blight": {
            "disease_id": "late_blight_tomato",
            "plant_id": "tomato",
            "name": "Tizon Tardio",
            "description": (
                "Enfermedad devastadora causada por Phytophthora infestans. "
                "Produce manchas humedas que se expanden rapidamente en "
                "condiciones de alta humedad."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas sistemicos como metalaxil.\n"
                "2. Mejorar drenaje y ventilacion del cultivo.\n"
                "3. Eliminar y destruir plantas infectadas.\n"
                "4. Monitorear pronosticos de clima para prevenir brotes.\n"
                "5. Usar variedades con resistencia al tizon tardio."
            ),
            "prevention": [
                "Monitoreo constante en epocas humedas",
                "Uso de variedades resistentes",
                "Buen espaciamiento entre plantas",
                "Aplicacion preventiva de fungicidas",
            ],
        },
        "Tomato___Septoria_leaf_spot": {
            "disease_id": "septoria_tomato",
            "plant_id": "tomato",
            "name": "Mancha Foliar por Septoria",
            "description": (
                "Enfermedad fungica causada por Septoria lycopersici. "
                "Produce pequenas manchas circulares con centros grises "
                "en las hojas inferiores."
            ),
            "severity": "media",
            "treatment": (
                "1. Eliminar hojas afectadas del cultivo.\n"
                "2. Aplicar fungicidas a base de clorotalonil.\n"
                "3. Rotar cultivos cada 3 anos.\n"
                "4. Usar mulch para prevenir salpicaduras.\n"
                "5. Evitar mojar el follaje al regar."
            ),
            "prevention": [
                "Eliminar residuos vegetales",
                "Rotacion de cultivos",
                "Riego por goteo",
                "Control de malezas",
            ],
        },
        "Tomato___Target_Spot": {
            "disease_id": "target_spot_tomato",
            "plant_id": "tomato",
            "name": "Mancha Objetivo",
            "description": (
                "Enfermedad fungica causada por Corynespora cassiicola. "
                "Produce lesiones circulares con anillos concentricos "
                "caracteristicos en hojas y frutos."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas especificos para mancha objetivo.\n"
                "2. Rotar cultivos para reducir inóculo.\n"
                "3. Evitar riego por aspersion.\n"
                "4. Eliminar restos de cultivos infectados."
            ),
            "prevention": [
                "Rotacion de cultivos",
                "Saneamiento del campo",
                "Control de humedad",
                "Monitoreo regular",
            ],
        },
        "Tomato___Leaf_Mold": {
            "disease_id": "leaf_mold_tomato",
            "plant_id": "tomato",
            "name": "Moho de la Hoja",
            "description": (
                "Enfermedad fungica causada por Passalora fulva. "
                "Produce manchas amarillas en el haz y moho "
                "aterciopelado en el enves de las hojas."
            ),
            "severity": "media",
            "treatment": (
                "1. Mejorar ventilacion del cultivo.\n"
                "2. Aplicar fungicidas preventivos.\n"
                "3. Reducir humedad relativa.\n"
                "4. Usar variedades resistentes.\n"
                "5. Eliminar hojas infectadas."
            ),
            "prevention": [
                "Buena ventilacion",
                "Control de humedad",
                "Variedades resistentes",
                "Saneamiento del cultivo",
            ],
        },
        "Tomato___Spider_mites": {
            "disease_id": "spider_mites_tomato",
            "plant_id": "tomato",
            "name": "Arana Roja",
            "description": (
                "Plaga causada por acaros Tetranychus urticae. "
                "Produce punteado amarillento en hojas, telaranas "
                "finas y debilitamiento general de la planta."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar acaricidas especificos.\n"
                "2. Mantener humedad adecuada (los acaros prefieren seco).\n"
                "3. Usar control biologico con acaros depredadores.\n"
                "4. Aplicar jabon potasico o aceite de neem.\n"
                "5. Eliminar hojas muy infestadas."
            ),
            "prevention": [
                "Mantener humedad ambiental",
                "Control biologico preventivo",
                "Monitoreo regular con lupa",
                "Evitar exceso de nitrogeno",
            ],
        },
        "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
            "disease_id": "tylcv_tomato",
            "plant_id": "tomato",
            "name": "Virus del Rizado Amarillo",
            "description": (
                "Enfermedad viral transmitida por mosca blanca Bemisia tabaci. "
                "Produce amarillamiento, enrollamiento de hojas y reduccion "
                "severa del crecimiento."
            ),
            "severity": "alta",
            "treatment": (
                "1. Controlar el vector (mosca blanca) con insecticidas.\n"
                "2. Usar barreras fisicas como mallas anti-insectos.\n"
                "3. Eliminar plantas infectadas inmediatamente.\n"
                "4. Usar variedades resistentes o tolerantes.\n"
                "5. Rotar cultivos y eliminar malezas hospederas."
            ),
            "prevention": [
                "Control de mosca blanca",
                "Uso de mallas protectoras",
                "Variedades resistentes",
                "Eliminar plantas enfermas",
            ],
        },
        "Tomato___Tomato_mosaic_virus": {
            "disease_id": "tomv_tomato",
            "plant_id": "tomato",
            "name": "Virus del Mosaico del Tomate",
            "description": (
                "Enfermedad viral que produce patrones de mosaico "
                "verde claro/oscuro en hojas, deformacion y reduccion "
                "de la produccion."
            ),
            "severity": "media",
            "treatment": (
                "1. Desinfectar herramientas de trabajo.\n"
                "2. Eliminar plantas infectadas.\n"
                "3. Controlar pulgones vectores.\n"
                "4. Usar semillas certificadas libres de virus.\n"
                "5. Lavarse las manos antes de manipular plantas."
            ),
            "prevention": [
                "Desinfeccion de herramientas",
                "Control de pulgones",
                "Semillas certificadas",
                "Higiene del personal",
            ],
        },
        "Tomato___healthy": {
            "disease_id": "healthy_tomato",
            "plant_id": "tomato",
            "name": "Saludable",
            "description": (
                "La planta de tomate se encuentra en buen estado de salud. "
                "No presenta signos de enfermedades o plagas."
            ),
            "severity": "ninguna",
            "treatment": (
                "Mantener los cuidados regulares:\n"
                "1. Riego adecuado y constante.\n"
                "2. Fertilizacion balanceada.\n"
                "3. Monitoreo periodico de plagas.\n"
                "4. Poda de hojas inferiores para ventilacion.\n"
                "5. Tutorado adecuado de las plantas."
            ),
            "prevention": [
                "Monitoreo regular",
                "Buenas practicas agricolas",
                "Nutricion balanceada",
                "Manejo integrado de plagas",
            ],
        },
        "Potato___Early_blight": {
            "disease_id": "early_blight_potato",
            "plant_id": "potato",
            "name": "Tizon Temprano de la Papa",
            "description": (
                "Enfermedad fungica causada por Alternaria solani. "
                "Similar al tizon temprano del tomate, produce manchas "
                "oscuras en hojas con anillos concentricos."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas a base de clorotalonil.\n"
                "2. Rotar cultivos por 2-3 anos.\n"
                "3. Usar tuberculos-semilla certificados.\n"
                "4. Eliminar residuos de cosecha.\n"
                "5. Mantener nutricion balanceada."
            ),
            "prevention": [
                "Rotacion de cultivos",
                "Tuberculos certificados",
                "Saneamiento del campo",
                "Nutricion adecuada",
            ],
        },
        "Potato___Late_blight": {
            "disease_id": "late_blight_potato",
            "plant_id": "potato",
            "name": "Tizon Tardio de la Papa",
            "description": (
                "Enfermedad historica causada por Phytophthora infestans. "
                "Responsable de la hambruna irlandesa. Extremadamente "
                "destructiva en condiciones humedas."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas sistemicos preventivos.\n"
                "2. Monitorear condiciones climaticas favorables.\n"
                "3. Eliminar plantas infectadas inmediatamente.\n"
                "4. Usar variedades resistentes.\n"
                "5. Cosechar en condiciones secas."
            ),
            "prevention": [
                "Variedades resistentes",
                "Monitoreo climatico",
                "Fungicidas preventivos",
                "Buen drenaje del campo",
            ],
        },
        "Potato___healthy": {
            "disease_id": "healthy_potato",
            "plant_id": "potato",
            "name": "Saludable",
            "description": (
                "El cultivo de papa se encuentra en buen estado fitosanitario."
            ),
            "severity": "ninguna",
            "treatment": "Mantener practicas agricolas estandar y monitoreo regular.",
            "prevention": [
                "Monitoreo periodico",
                "Buenas practicas de cultivo",
                "Riego adecuado",
                "Control de plagas",
            ],
        },
        # ----------------------------------------------------------------
        # Enfermedades expandidas (New Plant Diseases + PlantDoc)
        # ----------------------------------------------------------------
        "Apple___Apple_scab": {
            "disease_id": "apple_scab",
            "plant_id": "apple",
            "name": "Rona del Manzano",
            "description": (
                "Enfermedad fungica causada por Venturia inaequalis. Produce manchas "
                "oscuras aterciopeladas en hojas y frutos, causando deformaciones "
                "y caida prematura."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas preventivos a base de captan o mancozeb.\n"
                "2. Recolectar y destruir hojas caidas en otono.\n"
                "3. Podar para mejorar circulacion de aire.\n"
                "4. Usar variedades resistentes.\n"
                "5. Monitorear condiciones climaticas favorables (humedad + temperatura)."
            ),
            "prevention": [
                "Variedades resistentes",
                "Saneamiento de hojas caidas",
                "Poda de ventilacion",
                "Fungicidas preventivos en primavera",
            ],
        },
        "Apple___Black_rot": {
            "disease_id": "black_rot_apple",
            "plant_id": "apple",
            "name": "Podredumbre Negra",
            "description": (
                "Enfermedad fungica causada por Botryosphaeria obtusa. Produce "
                "lesiones oscuras en hojas, manchas en frutos y cancros en ramas."
            ),
            "severity": "alta",
            "treatment": (
                "1. Eliminar ramas infectadas y frutos momificados.\n"
                "2. Aplicar fungicidas a base de cobre o captan.\n"
                "3. Mantener buena sanidad del huerto.\n"
                "4. Evitar heridas en arboles durante la poda.\n"
                "5. Rotacion de cultivos si es posible."
            ),
            "prevention": [
                "Poda sanitaria regular",
                "Eliminar frutos infectados",
                "Fungicidas preventivos",
                "Control de insectos que causan heridas",
            ],
        },
        "Apple___Cedar_apple_rust": {
            "disease_id": "cedar_apple_rust",
            "plant_id": "apple",
            "name": "Roya del Manzano y Cedro",
            "description": (
                "Enfermedad fungica causada por Gymnosporangium juniperi-virginianae. "
                "Requiere dos hospederos: cedro y manzano. Produce manchas anaranjadas "
                "brillantes en hojas y frutos."
            ),
            "severity": "media",
            "treatment": (
                "1. Eliminar cedros cercanos al huerto si es factible.\n"
                "2. Aplicar fungicidas en primavera durante la liberacion de esporas.\n"
                "3. Usar variedades resistentes.\n"
                "4. Monitorear arboles de cedro para detectar agallas.\n"
                "5. Poda de ramas infectadas."
            ),
            "prevention": [
                "Eliminar cedros en 500m a la redonda",
                "Variedades resistentes",
                "Fungicidas en primavera",
                "Monitoreo de cedros cercanos",
            ],
        },
        "Corn___Cercospora_leaf_spot": {
            "disease_id": "cercospora_corn",
            "plant_id": "corn",
            "name": "Mancha Foliar por Cercospora",
            "description": (
                "Enfermedad fungica causada por Cercospora zeae-maydis. Produce "
                "lesiones rectangulares de color gris a marron en las hojas."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas foliares especificos.\n"
                "2. Rotar cultivos para reducir inoculo.\n"
                "3. Usar hibridos resistentes.\n"
                "4. Eliminar residuos de cosecha.\n"
                "5. Evitar riego por aspersion."
            ),
            "prevention": [
                "Rotacion de cultivos",
                "Hibridos resistentes",
                "Saneamiento del campo",
                "Manejo de residuos",
            ],
        },
        "Corn___Common_rust": {
            "disease_id": "common_rust_corn",
            "plant_id": "corn",
            "name": "Roya Comun del Maiz",
            "description": (
                "Enfermedad fungica causada por Puccinia sorghi. Produce pustulas "
                "pequenas de color marron-rojizo en ambas superficies de las hojas."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas foliares al detectar primeros sintomas.\n"
                "2. Usar hibridos resistentes.\n"
                "3. Sembrar en fechas que eviten condiciones favorables.\n"
                "4. Monitorear campos regularmente.\n"
                "5. Rotacion de cultivos."
            ),
            "prevention": [
                "Hibridos resistentes",
                "Monitoreo temprano",
                "Rotacion de cultivos",
                "Siembra en epoca adecuada",
            ],
        },
        "Corn___Northern_Leaf_Blight": {
            "disease_id": "northern_leaf_blight_corn",
            "plant_id": "corn",
            "name": "Tizon Norteño del Maiz",
            "description": (
                "Enfermedad fungica causada por Exserohilum turcicum. Produce "
                "lesiones alargadas de color gris-verde que se vuelven marrones, "
                "parecidas a cigarros."
            ),
            "severity": "alta",
            "treatment": (
                "1. Usar hibridos resistentes o tolerantes.\n"
                "2. Aplicar fungicidas foliares preventivos.\n"
                "3. Rotar cultivos con especies no hospederas.\n"
                "4. Eliminar residuos de cosecha.\n"
                "5. Evitar exceso de nitrogeno."
            ),
            "prevention": [
                "Hibridos resistentes",
                "Rotacion de cultivos",
                "Saneamiento de residuos",
                "Nutricion balanceada",
            ],
        },
        "Grape___Black_rot": {
            "disease_id": "black_rot_grape",
            "plant_id": "grape",
            "name": "Podredumbre Negra de la Vid",
            "description": (
                "Enfermedad fungica causada por Guignardia bidwellii. Afecta hojas, "
                "brotes y frutos, causando manchas oscuras y momificacion de bayas."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas protectores desde brotacion.\n"
                "2. Eliminar frutos momificados del vinedo.\n"
                "3. Podar para mejorar ventilacion.\n"
                "4. Monitorear durante periodos humedos.\n"
                "5. Usar variedades tolerantes."
            ),
            "prevention": [
                "Saneamiento de frutos viejos",
                "Poda de ventilacion",
                "Fungicidas preventivos",
                "Monitoreo en epocas humedas",
            ],
        },
        "Grape___Leaf_blight": {
            "disease_id": "leaf_blight_grape",
            "plant_id": "grape",
            "name": "Tizon Foliar de la Vid",
            "description": (
                "Enfermedad fungica que causa manchas irregulares en las hojas, "
                "reduciendo la capacidad fotosintetica de la planta."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas a base de cobre.\n"
                "2. Mejorar drenaje del suelo.\n"
                "3. Eliminar hojas afectadas.\n"
                "4. Evitar riego por aspersion.\n"
                "5. Mantener nutricion balanceada."
            ),
            "prevention": [
                "Buen drenaje",
                "Riego controlado",
                "Poda sanitaria",
                "Fungicidas preventivos",
            ],
        },
        "Grape___Esca_(Black_Measles)": {
            "disease_id": "esca_grape",
            "plant_id": "grape",
            "name": "Yesca de la Vid",
            "description": (
                "Complejo de enfermedades fungicas que afecta el tronco y hojas de "
                "la vid. Produce manchas internervales y deterioro progresivo de la cepa."
            ),
            "severity": "alta",
            "treatment": (
                "1. Podar y eliminar partes afectadas del tronco.\n"
                "2. Aplicar fungicidas en heridas de poda.\n"
                "3. Proteger heridas grandes con pasta fungicida.\n"
                "4. Evitar estres hidrico y nutricional.\n"
                "5. Marcar cepas enfermas para monitoreo."
            ),
            "prevention": [
                "Proteccion de heridas de poda",
                "Evitar estres de la planta",
                "Buen manejo del suelo",
                "Monitoreo de cepas",
            ],
        },
        "Peach___Bacterial_spot": {
            "disease_id": "bacterial_spot_peach",
            "plant_id": "peach",
            "name": "Mancha Bacteriana del Durazno",
            "description": (
                "Enfermedad bacteriana causada por Xanthomonas arboricola pv. pruni. "
                "Produce manchas necroticas en hojas y lesiones en frutos."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar productos a base de cobre en etapas tempranas.\n"
                "2. Usar variedades resistentes.\n"
                "3. Poda sanitaria de ramas afectadas.\n"
                "4. Evitar riego por aspersion.\n"
                "5. Control de insectos vectores."
            ),
            "prevention": [
                "Variedades resistentes",
                "Poda sanitaria",
                "Control de vectores",
                "Evitar exceso de humedad foliar",
            ],
        },
        "Pepper_bell___Bacterial_spot": {
            "disease_id": "bacterial_spot_pepper",
            "plant_id": "pepper",
            "name": "Mancha Bacteriana del Pimiento",
            "description": (
                "Enfermedad bacteriana que causa manchas necroticas en hojas, "
                "tallos y frutos del pimiento, reduciendo la calidad comercial."
            ),
            "severity": "alta",
            "treatment": (
                "1. Usar semillas certificadas libres de patogenos.\n"
                "2. Aplicar productos a base de cobre preventivamente.\n"
                "3. Rotar cultivos cada 2-3 anos.\n"
                "4. Eliminar residuos de cosecha.\n"
                "5. Evitar trabajar con plantas mojadas."
            ),
            "prevention": [
                "Semillas certificadas",
                "Rotacion de cultivos",
                "Saneamiento del campo",
                "Riego controlado",
            ],
        },
        "Strawberry___Leaf_scorch": {
            "disease_id": "leaf_scorch_strawberry",
            "plant_id": "strawberry",
            "name": "Quemadura Foliar de la Fresa",
            "description": (
                "Enfermedad fungica causada por Diplocarpon earlianum. Produce "
                "manchas purpuras o rojizas en hojas que se necrosan."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas especificos para fresa.\n"
                "2. Mejorar drenaje y reducir humedad.\n"
                "3. Eliminar hojas viejas e infectadas.\n"
                "4. Usar mulch para reducir salpicaduras.\n"
                "5. Rotar cultivos cada 3-4 anos."
            ),
            "prevention": [
                "Buen drenaje",
                "Mulch protector",
                "Eliminar hojas viejas",
                "Rotacion de cultivos",
            ],
        },
        "Squash___Powdery_mildew": {
            "disease_id": "powdery_mildew_squash",
            "plant_id": "squash",
            "name": "Mildiu Polvoriento de la Calabaza",
            "description": (
                "Enfermedad fungica que produce un polvo blanco en la superficie "
                "de las hojas, reduciendo la fotosintesis y debilitando la planta."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar azufre o bicarbonato de potasio.\n"
                "2. Mejorar circulacion de aire entre plantas.\n"
                "3. Eliminar hojas severamente infectadas.\n"
                "4. Evitar exceso de nitrogeno.\n"
                "5. Usar variedades resistentes."
            ),
            "prevention": [
                "Buena ventilacion",
                "Variedades resistentes",
                "Nutricion balanceada",
                "Monitoreo regular",
            ],
        },
        "Cherry___Powdery_mildew": {
            "disease_id": "powdery_mildew_cherry",
            "plant_id": "cherry",
            "name": "Mildiu Polvoriento del Cerezo",
            "description": (
                "Enfermedad fungica que cubre hojas y brotes con un micelio "
                "blanquecino, deformando el crecimiento nuevo."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas a base de azufre.\n"
                "2. Podar para mejorar ventilacion.\n"
                "3. Eliminar brotes afectados.\n"
                "4. Evitar exceso de nitrogeno.\n"
                "5. Monitoreo en primavera y otono."
            ),
            "prevention": [
                "Poda de ventilacion",
                "Fungicidas preventivos",
                "Nutricion balanceada",
                "Monitoreo estacional",
            ],
        },
        "Orange___Haunglongbing_(Citrus_greening)": {
            "disease_id": "citrus_greening",
            "plant_id": "orange",
            "name": "Enverdecimiento de los Citricos (HLB)",
            "description": (
                "Enfermedad bacteriana devastadora transmitida por el psilido "
                "asiatico de los citricos. Causa frutos deformes, amargos y "
                "muerte progresiva del arbol."
            ),
            "severity": "alta",
            "treatment": (
                "1. Eliminar arboles infectados inmediatamente.\n"
                "2. Controlar el psilido asiatico con insecticidas.\n"
                "3. Usar material de siembra certificado.\n"
                "4. Monitoreo constante de la plantacion.\n"
                "5. Reportar casos a sanidad vegetal."
            ),
            "prevention": [
                "Control del vector (psilido)",
                "Material certificado",
                "Eliminacion de arboles enfermos",
                "Monitoreo constante",
            ],
        },
        "Blueberry___healthy": {
            "disease_id": "healthy_blueberry",
            "plant_id": "blueberry",
            "name": "Saludable",
            "description": "La planta de arandano se encuentra en buen estado de salud.",
            "severity": "ninguna",
            "treatment": "Mantener cuidados regulares, suelo acido y riego adecuado.",
            "prevention": [
                "Monitoreo regular",
                "pH del suelo adecuado (4.5-5.5)",
                "Riego controlado",
                "Fertilizacion balanceada",
            ],
        },
        "Raspberry___healthy": {
            "disease_id": "healthy_raspberry",
            "plant_id": "raspberry",
            "name": "Saludable",
            "description": "La planta de frambuesa se encuentra en buen estado de salud.",
            "severity": "ninguna",
            "treatment": "Mantener cuidados regulares y poda anual.",
            "prevention": [
                "Monitoreo regular",
                "Poda anual",
                "Buen drenaje",
                "Fertilizacion balanceada",
            ],
        },
        "Soybean___healthy": {
            "disease_id": "healthy_soybean",
            "plant_id": "soybean",
            "name": "Saludable",
            "description": "El cultivo de soya se encuentra en buen estado fitosanitario.",
            "severity": "ninguna",
            "treatment": "Mantener practicas agricolas estandar.",
            "prevention": [
                "Monitoreo regular",
                "Rotacion de cultivos",
                "Buen drenaje",
                "Control de malezas",
            ],
        },
        # Enfermedades de New Plants Dataset
        "Banana___Black_Sigatoka": {
            "disease_id": "black_sigatoka_banana",
            "plant_id": "banana",
            "name": "Sigatoka Negra",
            "description": (
                "Enfermedad fungica causada por Mycosphaerella fijiensis. Es la "
                "enfermedad foliar mas destructiva del banano, causando necrosis "
                "y reduccion severa del area fotosintetica."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas sistemicos y protectores.\n"
                "2. Realizar deshoje sanitario semanal.\n"
                "3. Mejorar drenaje del suelo.\n"
                "4. Usar variedades resistentes como FHIA.\n"
                "5. Controlar densidad de siembra para reducir humedad."
            ),
            "prevention": [
                "Deshoje sanitario",
                "Variedades resistentes",
                "Buen drenaje",
                "Densidad de siembra adecuada",
            ],
        },
        "Banana___Panama_Wilt": {
            "disease_id": "panama_wilt_banana",
            "plant_id": "banana",
            "name": "Marchitez por Fusarium (Mal de Panama)",
            "description": (
                "Enfermedad fungica causada por Fusarium oxysporum f. sp. cubense. "
                "Produce marchitez, amarillamiento y muerte de la planta. La raza "
                "tropical 4 (TR4) es extremadamente devastadora."
            ),
            "severity": "alta",
            "treatment": (
                "1. No existe tratamiento curativo efectivo.\n"
                "2. Eliminar y destruir plantas infectadas.\n"
                "3. Desinfectar herramientas y calzado.\n"
                "4. Usar variedades resistentes donde existan.\n"
                "5. Establecer cuarentenas en areas afectadas."
            ),
            "prevention": [
                "Cuarentena estricta",
                "Desinfeccion de herramientas",
                "Material de siembra certificado",
                "Control de movimiento de suelo",
            ],
        },
        "Banana___Bunchy_Top": {
            "disease_id": "bunchy_top_banana",
            "plant_id": "banana",
            "name": "Virus del Cogollo Racimoso",
            "description": (
                "Enfermedad viral transmitida por el pulgon del banano (Pentalonia "
                "nigronervosa). Produce hojas erectas, cortas y amontonadas en "
                "el cogollo."
            ),
            "severity": "alta",
            "treatment": (
                "1. Eliminar plantas infectadas inmediatamente.\n"
                "2. Controlar el pulgon vector con insecticidas.\n"
                "3. Usar material de siembra certificado libre de virus.\n"
                "4. Establecer areas libres de la enfermedad.\n"
                "5. No trasladar material vegetal de zonas infectadas."
            ),
            "prevention": [
                "Control del pulgon vector",
                "Material certificado",
                "Eliminacion de plantas enfermas",
                "Cuarentena de areas nuevas",
            ],
        },
        "Coffee___Coffee_Leaf_Rust": {
            "disease_id": "coffee_leaf_rust",
            "plant_id": "coffee",
            "name": "Roya del Cafeto",
            "description": (
                "Enfermedad fungica causada por Hemileia vastatrix. Produce "
                "polvo anaranjado en el enves de las hojas, causando defoliacion "
                "y reduccion de produccion."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas a base de cobre o triazoles.\n"
                "2. Usar variedades resistentes (Catimor, Castillo).\n"
                "3. Manejar sombra para reducir humedad.\n"
                "4. Fertilizacion balanceada.\n"
                "5. Monitoreo constante en epocas de lluvia."
            ),
            "prevention": [
                "Variedades resistentes",
                "Manejo de sombra",
                "Nutricion balanceada",
                "Monitoreo en epocas lluviosas",
            ],
        },
        "Rice___Rice_Blast": {
            "disease_id": "rice_blast",
            "plant_id": "rice",
            "name": "Anublo del Arroz (Piricularia)",
            "description": (
                "Enfermedad fungica causada por Pyricularia oryzae. Es la enfermedad "
                "mas importante del arroz a nivel mundial, afectando hojas, nudos y "
                "paniculas."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas especificos (triciclazol, azoxistrobina).\n"
                "2. Usar variedades resistentes.\n"
                "3. Evitar exceso de nitrogeno.\n"
                "4. Sembrar en epocas adecuadas.\n"
                "5. Mantener lamina de agua uniforme."
            ),
            "prevention": [
                "Variedades resistentes",
                "Manejo de nitrogeno",
                "Epoca de siembra adecuada",
                "Monitoreo del cultivo",
            ],
        },
        "Rice___Bacterial_Blight": {
            "disease_id": "bacterial_blight_rice",
            "plant_id": "rice",
            "name": "Anublo Bacteriano del Arroz",
            "description": (
                "Enfermedad bacteriana causada por Xanthomonas oryzae pv. oryzae. "
                "Produce lesiones amarillentas en los bordes de las hojas que se "
                "vuelven blancas y necroticas."
            ),
            "severity": "alta",
            "treatment": (
                "1. Usar variedades resistentes.\n"
                "2. Aplicar productos a base de cobre.\n"
                "3. Evitar exceso de nitrogeno.\n"
                "4. Buen drenaje del campo.\n"
                "5. Usar semilla certificada."
            ),
            "prevention": [
                "Variedades resistentes",
                "Semilla certificada",
                "Nutricion balanceada",
                "Buen manejo del agua",
            ],
        },
        "Rice___Brown_Spot": {
            "disease_id": "brown_spot_rice",
            "plant_id": "rice",
            "name": "Mancha Marron del Arroz",
            "description": (
                "Enfermedad fungica causada por Bipolaris oryzae. Produce manchas "
                "circulares de color marron en hojas y granos, asociada a suelos "
                "deficientes en nutrientes."
            ),
            "severity": "media",
            "treatment": (
                "1. Corregir deficiencias nutricionales del suelo.\n"
                "2. Aplicar fungicidas en casos severos.\n"
                "3. Usar semilla certificada.\n"
                "4. Rotacion de cultivos.\n"
                "5. Mejorar drenaje del campo."
            ),
            "prevention": [
                "Suelos bien nutridos",
                "Semilla certificada",
                "Rotacion de cultivos",
                "Buen drenaje",
            ],
        },
        "Wheat___Wheat_Rust": {
            "disease_id": "wheat_rust",
            "plant_id": "wheat",
            "name": "Roya del Trigo",
            "description": (
                "Enfermedad fungica causada por Puccinia spp. Produce pustulas "
                "de color marron-rojizo en tallos y hojas. Puede causar perdidas "
                "devastadoras si no se controla."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas sistemicos (triazoles).\n"
                "2. Usar variedades resistentes o tolerantes.\n"
                "3. Sembrar en fechas tempranas.\n"
                "4. Monitoreo constante del cultivo.\n"
                "5. Eliminar plantas hospederas alternativas."
            ),
            "prevention": [
                "Variedades resistentes",
                "Siembra temprana",
                "Monitoreo constante",
                "Eliminar hospederos alternativos",
            ],
        },
        "Wheat___Powdery_Mildew": {
            "disease_id": "powdery_mildew_wheat",
            "plant_id": "wheat",
            "name": "Mildiu Polvoriento del Trigo",
            "description": (
                "Enfermedad fungica causada por Blumeria graminis f. sp. tritici. "
                "Produce un micelio blanco algodonoso en hojas, tallos y espigas."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas a base de azufre o triazoles.\n"
                "2. Usar variedades resistentes.\n"
                "3. Evitar exceso de nitrogeno.\n"
                "4. Rotacion de cultivos.\n"
                "5. Monitoreo en etapas tempranas."
            ),
            "prevention": [
                "Variedades resistentes",
                "Nutricion balanceada",
                "Rotacion de cultivos",
                "Monitoreo temprano",
            ],
        },
        "Wheat___Septoria": {
            "disease_id": "septoria_wheat",
            "plant_id": "wheat",
            "name": "Septoriosis del Trigo",
            "description": (
                "Enfermedad fungica causada por Septoria tritici. Produce manchas "
                "irregulares con centros grisaceos y bordes amarillos en las hojas."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas sistemicos.\n"
                "2. Rotar cultivos con no cereales.\n"
                "3. Usar variedades resistentes.\n"
                "4. Eliminar residuos de cosecha.\n"
                "5. Sembrar en epocas menos favorables al hongo."
            ),
            "prevention": [
                "Rotacion de cultivos",
                "Variedades resistentes",
                "Saneamiento de residuos",
                "Epoca de siembra adecuada",
            ],
        },
        "Cucumber___Downy_Mildew": {
            "disease_id": "downy_mildew_cucumber",
            "plant_id": "cucumber",
            "name": "Mildiu Velloso del Pepino",
            "description": (
                "Enfermedad fungica causada por Pseudoperonospora cubensis. Produce "
                "manchas angulares amarillas en el haz y moho grisaceo en el enves."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas sistemicos y protectores.\n"
                "2. Mejorar ventilacion del cultivo.\n"
                "3. Evitar riego por aspersion.\n"
                "4. Usar variedades resistentes.\n"
                "5. Eliminar residuos de cosecha."
            ),
            "prevention": [
                "Buena ventilacion",
                "Variedades resistentes",
                "Riego controlado",
                "Rotacion de cultivos",
            ],
        },
        "Cucumber___Powdery_Mildew": {
            "disease_id": "powdery_mildew_cucumber",
            "plant_id": "cucumber",
            "name": "Mildiu Polvoriento del Pepino",
            "description": (
                "Enfermedad fungica que cubre las hojas con un polvo blanco, "
                "reduciendo la fotosintesis y causando marchitez."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar azufre o bicarbonato de potasio.\n"
                "2. Mejorar circulacion de aire.\n"
                "3. Eliminar hojas muy afectadas.\n"
                "4. Evitar exceso de nitrogeno.\n"
                "5. Usar variedades tolerantes."
            ),
            "prevention": [
                "Buena ventilacion",
                "Nutricion balanceada",
                "Monitoreo regular",
                "Variedades tolerantes",
            ],
        },
        "Mango___Anthracnose": {
            "disease_id": "anthracnose_mango",
            "plant_id": "mango",
            "name": "Antracnosis del Mango",
            "description": (
                "Enfermedad fungica causada por Colletotrichum gloeosporioides. "
                "Produce manchas oscuras en hojas, flores y frutos, siendo la "
                "principal enfermedad postcosecha del mango."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas a base de cobre o procloraz.\n"
                "2. Podar para mejorar ventilacion.\n"
                "3. Recolectar y destruir frutos enfermos.\n"
                "4. Tratamiento postcosecha con agua caliente.\n"
                "5. Control de insectos que causan heridas."
            ),
            "prevention": [
                "Poda de ventilacion",
                "Saneamiento de frutos",
                "Control de insectos",
                "Tratamiento postcosecha",
            ],
        },
        "Mango___Powdery_Mildew": {
            "disease_id": "powdery_mildew_mango",
            "plant_id": "mango",
            "name": "Mildiu Polvoriento del Mango",
            "description": (
                "Enfermedad fungica que cubre inflorescencias y hojas nuevas con "
                "un polvo blanco, causando caida de flores y reduccion de cosecha."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar azufre en polvo o mojable.\n"
                "2. Aplicar fungicidas sistemicos en floracion.\n"
                "3. Podar ramas afectadas.\n"
                "4. Evitar exceso de nitrogeno.\n"
                "5. Monitorear durante la floracion."
            ),
            "prevention": [
                "Fungicidas en floracion",
                "Poda sanitaria",
                "Nutricion balanceada",
                "Monitoreo en epoca seca",
            ],
        },
        "Cassava___Cassava_Mosaic_Disease": {
            "disease_id": "cassava_mosaic",
            "plant_id": "cassava",
            "name": "Mosaico de la Yuca",
            "description": (
                "Enfermedad viral transmitida por la mosca blanca Bemisia tabaci. "
                "Produce patrones de mosaico verde-amarillo en hojas y reduce "
                "severamente el rendimiento de raices."
            ),
            "severity": "alta",
            "treatment": (
                "1. Usar estacas de siembra certificadas libres de virus.\n"
                "2. Controlar la mosca blanca con insecticidas.\n"
                "3. Eliminar plantas infectadas.\n"
                "4. Usar variedades resistentes.\n"
                "5. Rotar cultivos."
            ),
            "prevention": [
                "Material de siembra certificado",
                "Control de mosca blanca",
                "Variedades resistentes",
                "Eliminar plantas enfermas",
            ],
        },
        "Cassava___Cassava_Brown_Streak_Disease": {
            "disease_id": "cassava_brown_streak",
            "plant_id": "cassava",
            "name": "Rayado Marron de la Yuca",
            "description": (
                "Enfermedad viral que causa necrosis marron en las raices, "
                "haciendolas no comestibles. Transmitida por mosca blanca y "
                "material vegetal infectado."
            ),
            "severity": "alta",
            "treatment": (
                "1. Usar estacas certificadas libres de virus.\n"
                "2. Eliminar plantas sintomaticas.\n"
                "3. Controlar el vector (mosca blanca).\n"
                "4. Establecer zonas libres de la enfermedad.\n"
                "5. No mover material vegetal de zonas infectadas."
            ),
            "prevention": [
                "Material certificado",
                "Control del vector",
                "Cuarentena de areas nuevas",
                "Eliminacion de plantas enfermas",
            ],
        },
        "Cotton___Bacterial_Blight": {
            "disease_id": "bacterial_blight_cotton",
            "plant_id": "cotton",
            "name": "Tizon Bacteriano del Algodonero",
            "description": (
                "Enfermedad bacteriana causada por Xanthomonas citri pv. malvacearum. "
                "Produce manchas angulares en hojas y lesiones en capsulas."
            ),
            "severity": "media",
            "treatment": (
                "1. Usar semilla certificada.\n"
                "2. Aplicar productos a base de cobre.\n"
                "3. Rotar cultivos.\n"
                "4. Eliminar residuos de cosecha.\n"
                "5. Usar variedades resistentes."
            ),
            "prevention": [
                "Semilla certificada",
                "Variedades resistentes",
                "Rotacion de cultivos",
                "Saneamiento del campo",
            ],
        },
        "Sugarcane___Red_Rot": {
            "disease_id": "red_rot_sugarcane",
            "plant_id": "sugarcane",
            "name": "Podredumbre Roja de la Cana",
            "description": (
                "Enfermedad fungica causada por Colletotrichum falcatum. Produce "
                "manchas rojas internas en los tallos con marchitez y muerte de la planta."
            ),
            "severity": "alta",
            "treatment": (
                "1. Usar variedades resistentes.\n"
                "2. Usar esquejes de siembra sanos.\n"
                "3. Eliminar y destruir plantas infectadas.\n"
                "4. Rotacion de cultivos.\n"
                "5. Desinfectar herramientas de corte."
            ),
            "prevention": [
                "Variedades resistentes",
                "Esquejes sanos",
                "Desinfeccion de herramientas",
                "Rotacion de cultivos",
            ],
        },
        "Tea___Red_Spider_Mite": {
            "disease_id": "red_spider_mite_tea",
            "plant_id": "tea",
            "name": "Arana Roja del Te",
            "description": (
                "Plaga causada por acaros Oligonychus coffeae. Produce bronceado "
                "y caida de hojas, reduciendo la produccion de brotes tiernos."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar acaricidas especificos.\n"
                "2. Mantener humedad en el cultivo.\n"
                "3. Usar control biologico con acaros depredadores.\n"
                "4. Podar ramas muy infestadas.\n"
                "5. Evitar exceso de nitrogeno."
            ),
            "prevention": [
                "Mantener humedad",
                "Control biologico",
                "Nutricion balanceada",
                "Monitoreo regular",
            ],
        },
        "Onion___Purple_Blotch": {
            "disease_id": "purple_blotch_onion",
            "plant_id": "onion",
            "name": "Mancha Purpura de la Cebolla",
            "description": (
                "Enfermedad fungica causada por Alternaria porri. Produce manchas "
                "purpuras o marrones en hojas que se necrosan y mueren."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas protectores.\n"
                "2. Rotar cultivos cada 3-4 anos.\n"
                "3. Eliminar residuos de cosecha.\n"
                "4. Evitar riego por aspersion.\n"
                "5. Usar semilla tratada con fungicida."
            ),
            "prevention": [
                "Rotacion de cultivos",
                "Semilla tratada",
                "Saneamiento del campo",
                "Riego controlado",
            ],
        },
        "Onion___Downy_Mildew": {
            "disease_id": "downy_mildew_onion",
            "plant_id": "onion",
            "name": "Mildiu Velloso de la Cebolla",
            "description": (
                "Enfermedad fungica causada por Peronospora destructor. Produce "
                "un moho gris-violaceo en hojas, causando marchitez y muerte."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas sistemicos.\n"
                "2. Rotacion larga de cultivos.\n"
                "3. Mejorar drenaje.\n"
                "4. Eliminar plantas infectadas.\n"
                "5. Evitar siembras densas."
            ),
            "prevention": [
                "Rotacion larga",
                "Buen drenaje",
                "Densidad de siembra adecuada",
                "Monitoreo en epocas humedas",
            ],
        },
        "Bean___Angular_Leaf_Spot": {
            "disease_id": "angular_leaf_spot_bean",
            "plant_id": "bean",
            "name": "Mancha Angular del Frijol",
            "description": (
                "Enfermedad bacteriana causada por Pseudocercospora griseola. "
                "Produce manchas angulares delimitadas por venas en las hojas."
            ),
            "severity": "media",
            "treatment": (
                "1. Usar semilla certificada.\n"
                "2. Aplicar fungicidas a base de cobre.\n"
                "3. Rotar cultivos cada 2-3 anos.\n"
                "4. Eliminar residuos de cosecha.\n"
                "5. Evitar trabajar con plantas mojadas."
            ),
            "prevention": [
                "Semilla certificada",
                "Rotacion de cultivos",
                "Saneamiento del campo",
                "Manejo de humedad",
            ],
        },
        "Bean___Bean_Rust": {
            "disease_id": "bean_rust",
            "plant_id": "bean",
            "name": "Roya del Frijol",
            "description": (
                "Enfermedad fungica causada por Uromyces appendiculatus. Produce "
                "pustulas de color marron-rojizo en hojas, reduciendo el rendimiento."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas foliares.\n"
                "2. Usar variedades resistentes.\n"
                "3. Rotacion de cultivos.\n"
                "4. Eliminar residuos de cosecha.\n"
                "5. Sembrar en epocas secas."
            ),
            "prevention": [
                "Variedades resistentes",
                "Rotacion de cultivos",
                "Epoca de siembra adecuada",
                "Saneamiento del campo",
            ],
        },
        "Cabbage___Black_Rot": {
            "disease_id": "black_rot_cabbage",
            "plant_id": "cabbage",
            "name": "Podredumbre Negra del Repollo",
            "description": (
                "Enfermedad bacteriana causada por Xanthomonas campestris pv. "
                "campestris. Produce amarillamiento en forma de V en bordes de "
                "hojas y ennegrecimiento de venas."
            ),
            "severity": "alta",
            "treatment": (
                "1. Usar semilla certificada y tratada con agua caliente.\n"
                "2. Rotar cultivos cada 3-4 anos.\n"
                "3. Eliminar residuos de cosecha.\n"
                "4. Evitar riego por aspersion.\n"
                "5. Desinfectar herramientas."
            ),
            "prevention": [
                "Semilla certificada",
                "Rotacion larga",
                "Saneamiento del campo",
                "Desinfeccion de herramientas",
            ],
        },
        "Carrot___Alternaria_Leaf_Blight": {
            "disease_id": "alternaria_carrot",
            "plant_id": "carrot",
            "name": "Tizon Foliar de la Zanahoria",
            "description": (
                "Enfermedad fungica causada por Alternaria dauci. Produce manchas "
                "oscuras irregulares en hojas que se necrosan, reduciendo el "
                "desarrollo de la raiz."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas protectores.\n"
                "2. Rotar cultivos cada 2-3 anos.\n"
                "3. Usar semilla tratada.\n"
                "4. Eliminar residuos de cosecha.\n"
                "5. Evitar riego por aspersion."
            ),
            "prevention": [
                "Rotacion de cultivos",
                "Semilla tratada",
                "Saneamiento del campo",
                "Riego controlado",
            ],
        },
        "Papaya___Papaya_Ringspot": {
            "disease_id": "papaya_ringspot",
            "plant_id": "papaya",
            "name": "Mancha Anular de la Papaya",
            "description": (
                "Enfermedad viral transmitida por pulgones. Produce manchas en "
                "forma de anillos en hojas y frutos, atrofia y reduccion severa "
                "de la produccion."
            ),
            "severity": "alta",
            "treatment": (
                "1. Eliminar plantas infectadas.\n"
                "2. Controlar pulgones vectores.\n"
                "3. Usar variedades resistentes o transgenicas.\n"
                "4. Establecer barreras con cultivos trampa.\n"
                "5. No trasladar material vegetal de zonas infectadas."
            ),
            "prevention": [
                "Control de pulgones",
                "Variedades resistentes",
                "Barreras vegetales",
                "Eliminar plantas enfermas",
            ],
        },
        "Coconut___Caterpillar_Infestation": {
            "disease_id": "caterpillar_coconut",
            "plant_id": "coconut",
            "name": "Infestacion de Orugas en Coco",
            "description": (
                "Plaga causada por larvas de lepidopteros que defolian las palmas "
                "de coco, reduciendo la produccion y debilitando la planta."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar insecticidas biologicos (Bacillus thuringiensis).\n"
                "2. Usar control biologico con parasitoides.\n"
                "3. Eliminar manualmente orugas en infestaciones bajas.\n"
                "4. Mantener la salud general de la palma.\n"
                "5. Monitorear regularmente la plantacion."
            ),
            "prevention": [
                "Control biologico",
                "Monitoreo regular",
                "Mantener salud de palmas",
                "Uso de trampas de feromonas",
            ],
        },
        "Eggplant___Alternaria_Leaf_Spot": {
            "disease_id": "alternaria_eggplant",
            "plant_id": "eggplant",
            "name": "Mancha Foliar de la Berenjena",
            "description": (
                "Enfermedad fungica causada por Alternaria melongenae. Produce "
                "manchas circulares concentricas en hojas que se necrosan."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas protectores.\n"
                "2. Rotar cultivos.\n"
                "3. Eliminar hojas afectadas.\n"
                "4. Evitar riego por aspersion.\n"
                "5. Usar semilla certificada."
            ),
            "prevention": [
                "Rotacion de cultivos",
                "Semilla certificada",
                "Riego controlado",
                "Saneamiento del campo",
            ],
        },
        "Lemon___Lemon_Canker": {
            "disease_id": "lemon_canker",
            "plant_id": "lemon",
            "name": "Cancro de los Citricos",
            "description": (
                "Enfermedad bacteriana causada por Xanthomonas citri subsp. citri. "
                "Produce lesiones corchosas en hojas, ramas y frutos."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar productos a base de cobre.\n"
                "2. Podar y destruir ramas afectadas.\n"
                "3. Controlar el minador de la hoja.\n"
                "4. Usar cortinas rompevientos.\n"
                "5. Establecer cuarentenas en areas afectadas."
            ),
            "prevention": [
                "Cortinas rompevientos",
                "Control de minador",
                "Poda sanitaria",
                "Material de siembra certificado",
            ],
        },
        "Okra___Yellow_Vein_Mosaic": {
            "disease_id": "yellow_vein_mosaic_okra",
            "plant_id": "okra",
            "name": "Mosaico Amarillo de la Okra",
            "description": (
                "Enfermedad viral transmitida por mosca blanca. Produce "
                "amarillamiento de venas, reduccion del crecimiento y frutos "
                "pequenos y deformes."
            ),
            "severity": "alta",
            "treatment": (
                "1. Controlar mosca blanca con insecticidas.\n"
                "2. Eliminar plantas infectadas.\n"
                "3. Usar variedades resistentes.\n"
                "4. Usar mallas anti-insectos.\n"
                "5. Eliminar malezas hospederas."
            ),
            "prevention": [
                "Control de mosca blanca",
                "Variedades resistentes",
                "Mallas protectoras",
                "Control de malezas",
            ],
        },
        "Pomegranate___Pomegranate_Bacterial_Blight": {
            "disease_id": "bacterial_blight_pomegranate",
            "plant_id": "pomegranate",
            "name": "Tizon Bacteriano del Granado",
            "description": (
                "Enfermedad bacteriana causada por Xanthomonas axonopodis pv. "
                "punicae. Produce manchas oscuras en hojas, frutos y ramas."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar productos a base de cobre.\n"
                "2. Podar ramas infectadas.\n"
                "3. Eliminar frutos enfermos.\n"
                "4. Evitar riego por aspersion.\n"
                "5. Desinfectar herramientas de poda."
            ),
            "prevention": [
                "Poda sanitaria",
                "Desinfeccion de herramientas",
                "Riego controlado",
                "Monitoreo en epocas lluviosas",
            ],
        },
        "Rose___Black_Spot": {
            "disease_id": "black_spot_rose",
            "plant_id": "rose",
            "name": "Mancha Negra del Rosal",
            "description": (
                "Enfermedad fungica causada por Diplocarpon rosae. Produce manchas "
                "negras circulares en hojas que amarillean y caen prematuramente."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas sistemicos.\n"
                "2. Eliminar hojas caidas del suelo.\n"
                "3. Podar para mejorar ventilacion.\n"
                "4. Evitar mojar el follaje al regar.\n"
                "5. Usar variedades resistentes."
            ),
            "prevention": [
                "Saneamiento de hojas caidas",
                "Buena ventilacion",
                "Riego al suelo",
                "Variedades resistentes",
            ],
        },
        "Rose___Rose_Powdery_Mildew": {
            "disease_id": "powdery_mildew_rose",
            "plant_id": "rose",
            "name": "Mildiu Polvoriento del Rosal",
            "description": (
                "Enfermedad fungica que cubre hojas y brotes con un polvo blanco, "
                "deformando el crecimiento y reduciendo la floracion."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar azufre mojable o bicarbonato.\n"
                "2. Mejorar circulacion de aire.\n"
                "3. Podar partes afectadas.\n"
                "4. Evitar exceso de nitrogeno.\n"
                "5. Regar por la manana para que el follaje seque."
            ),
            "prevention": [
                "Buena ventilacion",
                "Nutricion balanceada",
                "Riego matutino",
                "Poda sanitaria",
            ],
        },
        "Sunflower___Downy_Mildew": {
            "disease_id": "downy_mildew_sunflower",
            "plant_id": "sunflower",
            "name": "Mildiu Velloso del Girasol",
            "description": (
                "Enfermedad fungica causada por Plasmopara halstedii. Produce "
                "enanismo, hojas cloroticas y moho blanco en el enves."
            ),
            "severity": "alta",
            "treatment": (
                "1. Usar semilla tratada con fungicida.\n"
                "2. Rotar cultivos cada 3-4 anos.\n"
                "3. Eliminar plantas infectadas.\n"
                "4. Usar variedades resistentes.\n"
                "5. Mejorar drenaje del suelo."
            ),
            "prevention": [
                "Semilla tratada",
                "Rotacion de cultivos",
                "Variedades resistentes",
                "Buen drenaje",
            ],
        },
        "Sunflower___Sunflower_Rust": {
            "disease_id": "sunflower_rust",
            "plant_id": "sunflower",
            "name": "Roya del Girasol",
            "description": (
                "Enfermedad fungica causada por Puccinia helianthi. Produce "
                "pustulas marrones en hojas que reducen el rendimiento de semilla."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas foliares.\n"
                "2. Usar variedades resistentes.\n"
                "3. Rotacion de cultivos.\n"
                "4. Eliminar residuos de cosecha.\n"
                "5. Sembrar en epocas menos favorables."
            ),
            "prevention": [
                "Variedades resistentes",
                "Rotacion de cultivos",
                "Saneamiento del campo",
                "Epoca de siembra adecuada",
            ],
        },
        "Guava___Guava_Wilt": {
            "disease_id": "guava_wilt",
            "plant_id": "guava",
            "name": "Marchitez de la Guayaba",
            "description": (
                "Enfermedad fungica causada por Fusarium oxysporum y otros patogenos "
                "del suelo. Produce marchitez, amarillamiento y muerte del arbol."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas al suelo.\n"
                "2. Mejorar drenaje.\n"
                "3. Eliminar arboles muertos.\n"
                "4. Usar portainjertos resistentes.\n"
                "5. Evitar heridas en raices."
            ),
            "prevention": [
                "Buen drenaje",
                "Portainjertos resistentes",
                "Evitar heridas en raices",
                "Saneamiento del huerto",
            ],
        },
        "Jute___Jute_Yellow_Mosaic": {
            "disease_id": "jute_yellow_mosaic",
            "plant_id": "jute",
            "name": "Mosaico Amarillo del Yute",
            "description": (
                "Enfermedad viral transmitida por mosca blanca. Produce patrones "
                "de mosaico amarillo en hojas y reduccion del crecimiento."
            ),
            "severity": "media",
            "treatment": (
                "1. Controlar mosca blanca.\n"
                "2. Eliminar plantas infectadas.\n"
                "3. Usar semilla certificada.\n"
                "4. Rotar cultivos.\n"
                "5. Eliminar malezas hospederas."
            ),
            "prevention": [
                "Control del vector",
                "Semilla certificada",
                "Rotacion de cultivos",
                "Control de malezas",
            ],
        },
        # Enfermedades PlantDoc
        "Aloe_Vera___Rot": {
            "disease_id": "aloe_rot",
            "plant_id": "aloe_vera",
            "name": "Podredumbre de la Sabila",
            "description": (
                "Enfermedad causada por exceso de humedad y hongos del suelo. "
                "Produce pudricion blanda en la base y raices de la planta."
            ),
            "severity": "alta",
            "treatment": (
                "1. Reducir frecuencia de riego drasticamente.\n"
                "2. Mejorar drenaje del sustrato.\n"
                "3. Eliminar partes podridas.\n"
                "4. Usar sustrato arenoso con buen drenaje.\n"
                "5. Aplicar fungicida en la base."
            ),
            "prevention": [
                "Sustrato bien drenado",
                "Riego espaciado",
                "Maceta con agujeros",
                "Evitar encharcamiento",
            ],
        },
        "Maize___Fall_Armyworm": {
            "disease_id": "fall_armyworm_maize",
            "plant_id": "maize",
            "name": "Gusano Cogollero del Maiz",
            "description": (
                "Plaga causada por larvas de Spodoptera frugiperda. Es una de las "
                "plagas mas destructivas del maiz, alimentandose de hojas y el "
                "cogollo de la planta."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar insecticidas especificos al cogollo.\n"
                "2. Usar control biologico (Bacillus thuringiensis, avispas).\n"
                "3. Usar variedades Bt (transgenicas resistentes).\n"
                "4. Monitoreo temprano con trampas de feromonas.\n"
                "5. Rotacion de cultivos."
            ),
            "prevention": [
                "Variedades Bt resistentes",
                "Monitoreo con trampas",
                "Control biologico",
                "Rotacion de cultivos",
            ],
        },
        "Chilli___Leaf_Curl": {
            "disease_id": "leaf_curl_chilli",
            "plant_id": "chilli",
            "name": "Rizado de la Hoja del Chile",
            "description": (
                "Enfermedad viral transmitida por mosca blanca. Produce "
                "enrollamiento y amarillamiento de hojas, reduciendo la "
                "produccion de frutos."
            ),
            "severity": "alta",
            "treatment": (
                "1. Controlar mosca blanca con insecticidas.\n"
                "2. Eliminar plantas infectadas.\n"
                "3. Usar variedades resistentes.\n"
                "4. Usar mallas anti-insectos en almácigos.\n"
                "5. Eliminar malezas hospederas."
            ),
            "prevention": [
                "Control de mosca blanca",
                "Variedades resistentes",
                "Mallas protectoras",
                "Control de malezas",
            ],
        },
        "Groundnut___Early_Leaf_Spot": {
            "disease_id": "early_leaf_spot_groundnut",
            "plant_id": "groundnut",
            "name": "Mancha Foliar Temprana del Mani",
            "description": (
                "Enfermedad fungica causada por Cercospora arachidicola. Produce "
                "manchas circulares marrones en hojas que causan defoliacion."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas foliares.\n"
                "2. Rotar cultivos cada 2-3 anos.\n"
                "3. Usar variedades resistentes.\n"
                "4. Eliminar residuos de cosecha.\n"
                "5. Sembrar en epocas menos humedas."
            ),
            "prevention": [
                "Rotacion de cultivos",
                "Variedades resistentes",
                "Saneamiento del campo",
                "Epoca de siembra adecuada",
            ],
        },
        "Paddy___Blast": {
            "disease_id": "paddy_blast",
            "plant_id": "paddy",
            "name": "Anublo del Arroz (Piricularia)",
            "description": (
                "Enfermedad fungica causada por Pyricularia oryzae. Misma enfermedad "
                "que Rice Blast. Afecta hojas, nudos y paniculas del arroz."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas especificos.\n"
                "2. Usar variedades resistentes.\n"
                "3. Evitar exceso de nitrogeno.\n"
                "4. Sembrar en epocas adecuadas.\n"
                "5. Mantener lamina de agua uniforme."
            ),
            "prevention": [
                "Variedades resistentes",
                "Manejo de nitrogeno",
                "Epoca de siembra adecuada",
                "Monitoreo del cultivo",
            ],
        },
        "Watermelon___Downy_Mildew": {
            "disease_id": "downy_mildew_watermelon",
            "plant_id": "watermelon",
            "name": "Mildiu Velloso de la Sandia",
            "description": (
                "Enfermedad fungica causada por Pseudoperonospora cubensis. Produce "
                "manchas angulares amarillas en el haz y moho gris en el enves."
            ),
            "severity": "alta",
            "treatment": (
                "1. Aplicar fungicidas sistemicos y protectores.\n"
                "2. Mejorar ventilacion del cultivo.\n"
                "3. Evitar riego por aspersion.\n"
                "4. Usar variedades resistentes.\n"
                "5. Monitoreo constante en epocas lluviosas."
            ),
            "prevention": [
                "Buena ventilacion",
                "Variedades resistentes",
                "Riego controlado",
                "Monitoreo en epocas humedas",
            ],
        },
        "Spinach___White_Rust": {
            "disease_id": "white_rust_spinach",
            "plant_id": "spinach",
            "name": "Roya Blanca de la Espinaca",
            "description": (
                "Enfermedad fungica causada por Albugo occidentalis. Produce "
                "pustulas blancas en el enves de las hojas, reduciendo la calidad "
                "comercial."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar fungicidas protectores.\n"
                "2. Rotar cultivos.\n"
                "3. Mejorar drenaje.\n"
                "4. Eliminar residuos de cosecha.\n"
                "5. Evitar riego por aspersion."
            ),
            "prevention": [
                "Rotacion de cultivos",
                "Buen drenaje",
                "Saneamiento del campo",
                "Riego controlado",
            ],
        },
        "Tulsi___Powdery_Mildew": {
            "disease_id": "powdery_mildew_tulsi",
            "plant_id": "tulsi",
            "name": "Mildiu Polvoriento de la Albahaca Santa",
            "description": (
                "Enfermedad fungica que cubre las hojas con un polvo blanco, "
                "reduciendo el valor medicinal y comercial de la planta."
            ),
            "severity": "media",
            "treatment": (
                "1. Aplicar azufre o bicarbonato de potasio.\n"
                "2. Mejorar circulacion de aire.\n"
                "3. Eliminar hojas afectadas.\n"
                "4. Evitar exceso de humedad.\n"
                "5. Usar extractos botanicos (neem)."
            ),
            "prevention": [
                "Buena ventilacion",
                "Riego controlado",
                "Extractos botanicos",
                "Monitoreo regular",
            ],
        },
    }

    @classmethod
    def get_info(cls, class_id: str) -> dict:
        """
        Obtiene la informacion detallada de una enfermedad/planta
        a partir del class_id del modelo.

        Args:
            class_id: Identificador de clase del modelo (ej: 'Tomato___Early_blight').

        Returns:
            Dict con informacion detallada, o un dict por defecto si no se encuentra.
        """
        if class_id in cls.DISEASE_CATALOG:
            return cls.DISEASE_CATALOG[class_id]

        # Si no esta en el catalogo, retornar informacion generica
        parts = class_id.split("___")
        plant = parts[0].replace("_", " ") if len(parts) > 0 else "desconocida"
        disease = (
            parts[1].replace("_", " ") if len(parts) > 1 else "no identificada"
        )

        return {
            "disease_id": class_id.lower(),
            "plant_id": plant.lower().replace(" ", "_"),
            "name": disease,
            "description": f"Informacion detallada no disponible para {disease} en {plant}. Se recomienda consultar con un especialista agricola.",
            "severity": "desconocida",
            "treatment": "Consultar con un ingeniero agronomo para diagnostico y tratamiento especifico.",
            "prevention": [
                "Monitoreo regular del cultivo",
                "Buenas practicas agricolas",
                "Consultar con especialista",
            ],
        }

    @classmethod
    def get_all_disease_ids(cls) -> list:
        """Retorna todos los disease_id disponibles en el catalogo."""
        return [
            info["disease_id"] for info in cls.DISEASE_CATALOG.values()
        ]

    @classmethod
    def get_by_plant(cls, plant_id: str) -> list:
        """
        Filtra enfermedades por planta.

        Args:
            plant_id: ID de la planta (ej: 'tomato', 'potato').

        Returns:
            Lista de enfermedades asociadas a la planta.
        """
        return [
            info for info in cls.DISEASE_CATALOG.values()
            if info["plant_id"] == plant_id
        ]

    @classmethod
    def get_by_severity(cls, severity: str) -> list:
        """
        Filtra enfermedades por nivel de severidad.

        Args:
            severity: Nivel de severidad ('alta', 'media', 'ninguna').

        Returns:
            Lista de enfermedades con esa severidad.
        """
        return [
            info for info in cls.DISEASE_CATALOG.values()
            if info["severity"] == severity
        ]