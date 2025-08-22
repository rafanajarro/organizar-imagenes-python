import os

# Ruta de la carpeta
carpeta = ''

# Obtener lista de archivos en la carpeta
archivos = sorted(os.listdir(carpeta))

# Renombrar cada archivo
for i, archivo in enumerate(archivos, start=1):
    # Extraer extensión del archivo
    extension = os.path.splitext(archivo)[1]
    # Crear el nuevo nombre
    nuevo_nombre = f"img_{i:02}{extension}"
    # Renombrar el archivo
    os.rename(os.path.join(carpeta, archivo), os.path.join(carpeta, nuevo_nombre))

print("Archivos renombrados correctamente.")
