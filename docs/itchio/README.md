# Kit para publicar CabreChess en itch.io (sin publicar)

Todo lo necesario para armar la página de CabreChess en itch.io. **Nada de esto
está publicado**: la cuenta de itch.io la crea Federico y la subida la hace él
(o se hace con su OK) siguiendo [CHECKLIST.md](CHECKLIST.md).

| Archivo | Para qué |
| ------- | -------- |
| [CHECKLIST.md](CHECKLIST.md) | Paso a paso: crear la cuenta, conectar PayPal, crear la página, subir builds y publicar. |
| [pagina_es.md](pagina_es.md) | Textos de la página en español (corto, largo, tags, precio sugerido, Ko-fi). |
| [pagina_en.md](pagina_en.md) | Los mismos textos en inglés (recomendado como idioma principal en itch.io). |
| [assets.md](assets.md) | Qué assets del release subir, a qué canal de butler y cuáles no. |
| [butler_upload.sh](butler_upload.sh) | Script de subida con butler, parametrizado. Por defecto **solo muestra** lo que haría. |
| `cover.png` | Portada 630x500 (la medida que pide itch.io). |
| `screenshots/` | Capturas 1100x780 en inglés para la galería. |

Las imágenes se regeneran con `python tools/itchio_assets.py` (sin pantalla).
