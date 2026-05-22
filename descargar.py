# ===============================
# DESCARGADOR DE IMÁGENES
# ===============================

import requests

# URL imagen
url = "https://picsum.photos/400"

# Hacer petición
respuesta = requests.get(url)

# Guardar imagen
with open("imagen.jpg", "wb") as archivo:

    archivo.write(respuesta.content)

print("✅ Imagen descargada correctamente")