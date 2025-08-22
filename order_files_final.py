import os
import hashlib
from PIL import Image, ExifTags
from datetime import datetime
from shutil import move

def generate_file_hash(file_path):
    """Genera un hash único para cualquier archivo."""
    hash_md5 = hashlib.md5()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_md5.update(chunk)
    return hash_md5.hexdigest()

def get_exif_creation_date(image_path):
    """Obtiene la fecha de creación desde los metadatos EXIF de una imagen."""
    try:
        with Image.open(image_path) as img:
            exif_data = img._getexif()
            if exif_data:
                for tag, value in exif_data.items():
                    tag_name = ExifTags.TAGS.get(tag)
                    if tag_name == "DateTimeOriginal":
                        return datetime.strptime(value, "%Y:%m:%d %H:%M:%S")
    except Exception as e:
        print(f"No se pudo obtener EXIF de {image_path}: {e}")
    return None

def get_creation_year(file_path):
    """Obtiene el año de creación de un archivo."""
    try:
        if file_path.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff')):
            exif_date = get_exif_creation_date(file_path)
            if exif_date:
                return exif_date.year

        # Usar fecha del sistema si no hay EXIF
        stat = os.stat(file_path)
        if hasattr(stat, 'st_birthtime'):  # Fecha de creación en sistemas compatibles
            timestamp = stat.st_birthtime
        else:  # Fecha de modificación
            timestamp = stat.st_mtime
        return datetime.fromtimestamp(timestamp).year
    except Exception as e:
        print(f"No se pudo determinar el año para {file_path}: {e}")
        return "SinFecha"

def organize_files(folder_path, output_path):
    """Organiza archivos por único/duplicado, tipo, año, y maneja errores."""
    file_hashes = {}  # Guardar hashes para identificar duplicados
    os.makedirs(output_path, exist_ok=True)

    # Crear carpeta de errores
    error_folder = os.path.join(output_path, "Error")
    os.makedirs(error_folder, exist_ok=True)

    # Extensiones soportadas
    image_extensions = ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff')
    video_extensions = ('.mp4', '.avi', '.mov', '.mkv', '.wmv')
    audio_extensions = ('.mp3', '.wav', '.ogg', '.flac', '.aac')

    for root, _, files in os.walk(folder_path):
        for file_name in files:
            file_path = os.path.join(root, file_name)
            try:
                # Determinar el tipo de archivo
                if file_name.lower().endswith(image_extensions):
                    file_type = "Imágenes"
                elif file_name.lower().endswith(video_extensions):
                    file_type = "Videos"
                elif file_name.lower().endswith(audio_extensions):
                    file_type = "Audios"
                else:
                    file_type = "Otros"

                year = get_creation_year(file_path) or "SinFecha"
                file_hash = generate_file_hash(file_path)

                # Crear rutas base solo si es necesario
                base_dir_duplicates = os.path.join(output_path, "Duplicados", file_type, str(year))
                base_dir_uniques = os.path.join(output_path, "Únicos", file_type, str(year))

                # Clasificar por único o duplicado
                if file_hash in file_hashes:
                    # Duplicado: guardar en carpeta de duplicados
                    if not os.path.exists(base_dir_duplicates):
                        os.makedirs(base_dir_duplicates, exist_ok=True)

                    duplicate_count = len([f for f in os.listdir(base_dir_duplicates) if file_name in f]) + 1
                    duplicate_name = f"duplicate_{duplicate_count}_{file_name}"
                    move(file_path, os.path.join(base_dir_duplicates, duplicate_name))
                else:
                    # Único: guardar en carpeta de únicos
                    if not os.path.exists(base_dir_uniques):
                        os.makedirs(base_dir_uniques, exist_ok=True)

                    unique_name = f"{len(os.listdir(base_dir_uniques)) + 1:04d}{os.path.splitext(file_name)[1]}"
                    move(file_path, os.path.join(base_dir_uniques, unique_name))
                    file_hashes[file_hash] = True

            except Exception as e:
                print(f"Error procesando {file_path}: {e}")
                move(file_path, os.path.join(error_folder, file_name))

    print("----------------------------------------------------------------------------------")
    print("El proceso ha terminado. Los archivos han sido organizados.")

# Ruta de la carpeta original y carpeta de salida
source_folder = ""  # Cambia esta ruta por la carpeta de origen
output_folder = ""  # Carpeta de destino
organize_files(source_folder, output_folder)
