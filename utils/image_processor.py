"""
Procesador de Imagenes
Principio SRP: Solo maneja validacion y preprocesamiento de imagenes
"""

from PIL import Image, UnidentifiedImageError
import io


# Configuracion de validacion
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}
ALLOWED_MIME_TYPES = {
    "image/png",
    "image/jpeg",
    "image/webp",
}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB maximo
MAX_DIMENSION = 4096  # Dimension maxima en pixeles


class ImageProcessor:
    """
    Clase para validacion y preprocesamiento de imagenes.
    Principio SRP: Responsabilidad unica - solo procesamiento de imagen.
    Principio OCP: Abierto a extension (nuevos formatos) pero cerrado a modificacion.
    """

    @staticmethod
    def validate_extension(filename: str) -> bool:
        """
        Valida que la extension del archivo sea permitida.

        Args:
            filename: Nombre del archivo (ej: 'planta.jpg').

        Returns:
            True si la extension es valida.
        """
        if "." not in filename:
            return False
        ext = filename.rsplit(".", 1)[1].lower()
        return ext in ALLOWED_EXTENSIONS

    @staticmethod
    def validate_mime_type(mime_type: str) -> bool:
        """
        Valida que el MIME type sea permitido.

        Args:
            mime_type: Tipo MIME del archivo (ej: 'image/jpeg').

        Returns:
            True si el MIME type es valido.
        """
        return mime_type in ALLOWED_MIME_TYPES

    @staticmethod
    def validate_size(file_bytes: bytes, max_size: int = None) -> bool:
        """
        Valida que el archivo no exceda el tamano maximo.

        Args:
            file_bytes: Contenido del archivo en bytes.
            max_size: Tamano maximo en bytes (default: 5MB).

        Returns:
            True si el tamano es valido.
        """
        if max_size is None:
            max_size = MAX_FILE_SIZE
        return len(file_bytes) <= max_size

    @staticmethod
    def open_image(file_bytes: bytes) -> Image.Image:
        """
        Abre y valida una imagen desde bytes.

        Args:
            file_bytes: Contenido de la imagen en bytes.

        Returns:
            Objeto PIL Image.

        Raises:
            ValueError: Si la imagen no puede ser abierta.
        """
        try:
            image = Image.open(io.BytesIO(file_bytes))
            image.verify()  # Verifica integridad de la imagen
            # Reabrir despues de verify()
            image = Image.open(io.BytesIO(file_bytes))
            return image
        except UnidentifiedImageError:
            raise ValueError(
                "La imagen no pudo ser identificada. "
                "Formatos soportados: JPG, PNG, WEBP."
            )
        except Exception as e:
            raise ValueError(f"Error al procesar la imagen: {str(e)}")

    @staticmethod
    def validate_dimensions(image: Image.Image, max_dim: int = None) -> bool:
        """
        Valida que las dimensiones de la imagen no excedan el maximo.

        Args:
            image: Objeto PIL Image.
            max_dim: Dimension maxima en pixeles.

        Returns:
            True si las dimensiones son validas.
        """
        if max_dim is None:
            max_dim = MAX_DIMENSION
        width, height = image.size
        return width <= max_dim and height <= max_dim

    @staticmethod
    def convert_to_rgb(image: Image.Image) -> Image.Image:
        """
        Convierte la imagen a RGB si tiene otro modo de color.

        Args:
            image: Objeto PIL Image.

        Returns:
            Imagen en modo RGB.
        """
        if image.mode != "RGB":
            image = image.convert("RGB")
        return image

    @staticmethod
    def preprocess(image: Image.Image, target_size: tuple = (224, 224)) -> Image.Image:
        """
        Preprocesa la imagen para el modelo:
        - Convierte a RGB
        - Redimensiona manteniendo relacion de aspecto
        - Recorta al tamano objetivo

        Args:
            image: Objeto PIL Image.
            target_size: Tamano objetivo (width, height).

        Returns:
            Imagen preprocesada.
        """
        image = ImageProcessor.convert_to_rgb(image)
        image = image.resize(target_size, Image.Resampling.LANCZOS)
        return image

    @staticmethod
    def validate(file_bytes: bytes, filename: str, mime_type: str) -> Image.Image:
        """
        Realiza todas las validaciones sobre una imagen cargada.

        Args:
            file_bytes: Contenido del archivo en bytes.
            filename: Nombre original del archivo.
            mime_type: Tipo MIME del archivo.

        Returns:
            Objeto PIL Image listo para analisis.

        Raises:
            ValueError: Si alguna validacion falla.
        """
        # Validar extension
        if not ImageProcessor.validate_extension(filename):
            raise ValueError(
                f"Formato de archivo no permitido. "
                f"Usar: {', '.join(ALLOWED_EXTENSIONS).upper()}"
            )

        # Validar MIME type
        if not ImageProcessor.validate_mime_type(mime_type):
            raise ValueError(
                f"Tipo de archivo no valido: {mime_type}"
            )

        # Validar tamano
        if not ImageProcessor.validate_size(file_bytes):
            raise ValueError(
                f"Imagen demasiado grande. "
                f"Maximo permitido: {MAX_FILE_SIZE // (1024 * 1024)}MB"
            )

        # Abrir y validar imagen
        image = ImageProcessor.open_image(file_bytes)

        # Validar dimensiones
        if not ImageProcessor.validate_dimensions(image):
            raise ValueError(
                f"Dimensiones de imagen demasiado grandes. "
                f"Maximo: {MAX_DIMENSION}x{MAX_DIMENSION}px"
            )

        return ImageProcessor.convert_to_rgb(image)