# youtube-playlist-mp3-downloader

Script en Python para **descargar playlists de YouTube en formato MP3** de manera automática, organizando cada lista en una carpeta separada.

---

## 📂 Estructura del proyecto

```
.
├── DescargarListas_Youtube.py   # Script principal
├── musica_descargada/           # Carpeta donde se guardarán las descargas
```

---

## ⚙️ Requisitos

- Python 3.8+
- [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) instalado en el sistema.
- [`ffmpeg`](https://ffmpeg.org/) instalado y accesible en la terminal (requerido para extraer audio).

Instalación de dependencias:
```bash
pip install yt-dlp
sudo apt-get install ffmpeg   # En Linux
# En Windows: instalar ffmpeg y agregarlo al PATH
```

---

## 🚀 Uso

1. Edita la lista de URLs en `DescargarListas_Youtube.py`:
   ```python
   urls_playlists = [
       "https://www.youtube.com/watch?v=VIDEO_ID&list=LISTA1",
       "https://www.youtube.com/watch?v=VIDEO_ID&list=LISTA2"
   ]
   ```

2. Ejecuta el script:
   ```bash
   python DescargarListas_Youtube.py
   ```

3. Cada playlist se descargará en:
   ```
   musica_descargada/NOMBRE_PLAYLIST/
   ```

Los audios estarán en formato **MP3** con calidad **192 kbps**.

---

## 🛠️ Personalización

- Cambia la calidad del audio editando:
  ```python
  "--audio-quality", "192K"
  ```
- Modifica el formato de salida (`mp3`, `m4a`, `wav`) en:
  ```python
  "--audio-format", "mp3"
  ```

---

## ⚠️ Notas

- El script ignora videos eliminados o privados para no interrumpir la descarga (`--ignore-errors`).
- Los nombres de carpetas se sanitizan automáticamente para evitar errores en el sistema operativo.
- Respeta los términos de servicio de YouTube: usa este script solo para contenido autorizado.

---

## 📜 Licencia

Uso personal y educativo. Ajusta la licencia según tus necesidades.

---

*Generado automáticamente el 2025-08-30*
