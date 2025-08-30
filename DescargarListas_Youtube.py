import os
import subprocess
import re

# Lista de URLs de playlists
urls_playlists = [
    "https://www.youtube.com/watch?v=SQCSxqScSVQ&list=PLGBuKfnErZlDSR8vN4nse7MI_bQqYvopq",
    "https://www.youtube.com/watch?v=jEEfHOdhJJY&list=PLzTBwhZ3yHts4AccQu7w9HLF9Ly1jVvSe"
]

def sanitizar_nombre(nombre):
    # Quita caracteres no válidos para nombres de carpeta y acorta si es muy largo
    nombre = re.sub(r'[\\/*?:"<>|]', "_", nombre)
    return nombre.strip()[:100]  # Limita longitud a 100 caracteres

def obtener_nombre_playlist(url_playlist):
    resultado = subprocess.run([
        "yt-dlp", "--flat-playlist", "--print", "%(playlist_title)s", url_playlist
    ], capture_output=True, text=True)

    if resultado.returncode != 0 or not resultado.stdout.strip():
        return "Playlist_Sin_Nombre"

    # Tomar la primera línea, eliminar repeticiones masivas
    lineas = resultado.stdout.strip().splitlines()
    nombre_unico = lineas[0]
    return sanitizar_nombre(nombre_unico)

def descargar_playlist_mp3(url_playlist):
    nombre_playlist = obtener_nombre_playlist(url_playlist)
    carpeta_destino = os.path.join("musica_descargada", nombre_playlist)

    if not os.path.exists(carpeta_destino):
        os.makedirs(carpeta_destino)

    print(f"🎵 Descargando: {nombre_playlist} → Carpeta: {carpeta_destino}\n")

    comando = [
        "yt-dlp",
        "--extract-audio",
        "--audio-format", "mp3",
        "--audio-quality", "192K",
        "--ignore-errors",  # Ignorar videos eliminados
        "-o", os.path.join(carpeta_destino, "%(title)s.%(ext)s"),
        url_playlist
    ]

    subprocess.run(comando)
    print(f"✅ Playlist completada: {nombre_playlist}\n" + "-" * 50 + "\n")

# Descargar todas las playlists
for url in urls_playlists:
    descargar_playlist_mp3(url)
