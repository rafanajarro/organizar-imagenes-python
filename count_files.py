import os

def count_files_and_directories(directory):
    """Cuenta el total de elementos, imágenes, otros archivos y carpetas en una carpeta y sus subcarpetas."""
    total_files = 0
    image_files = 0
    other_files = 0
    total_folders = 0

    # Extensiones de imágenes soportadas
    image_extensions = ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff')

    for root, dirs, files in os.walk(directory):
        total_folders += len(dirs)  # Cuenta las subcarpetas en el directorio actual
        for file in files:
            total_files += 1
            if file.lower().endswith(image_extensions):
                image_files += 1
            else:
                other_files += 1

    return total_files, image_files, other_files, total_folders

# Ruta de la carpeta principal
main_folder = ""  # Cambia esta ruta por la carpeta que deseas analizar

# Llamada a la función
total_files, image_files, other_files, total_folders = count_files_and_directories(main_folder)

# Mostrar resultados
print(f"-------------------------------------------")
print(f"Resultados para la carpeta: {main_folder}")
print(f"Total de elementos: {total_files}")
print(f"Total de imágenes: {image_files}")
print(f"Total de otros archivos: {other_files}")
print(f"Total de carpetas: {total_folders}")
