# Camino Scrapper

Este proyecto es un scraper en Python que extrae los puntos de "El Camino" de San Josemaría Escrivá desde el sitio web [leercamino.org](https://www.leercamino.org) y los guarda en un archivo CSV.

## Descripción

"El Camino" es un libro espiritual escrito por San Josemaría Escrivá. Este script automatiza la extracción de cada punto de los capítulos, organizándolos en un formato estructurado para facilitar su lectura o análisis.

El script recorre los capítulos y puntos definidos en el código, realiza solicitudes HTTP al sitio web, parsea el contenido HTML y extrae el texto de cada punto. Finalmente, guarda toda la información en un archivo CSV llamado `camino_completo.csv`.

## Requisitos

- Python 3.x
- Bibliotecas: `requests`, `beautifulsoup4`

## Instalación

1. Clona o descarga este repositorio.
2. Instala las dependencias:

   ```bash
   pip install requests beautifulsoup4
   ```

## Uso

Ejecuta el script principal:

```bash
python main.py
```

El script comenzará a extraer los puntos capítulo por capítulo. Una vez completado, generará el archivo `camino_completo.csv` en el directorio actual.

**Nota:** El script incluye un retraso de 0.3 segundos entre solicitudes para no sobrecargar el servidor. Respeta los términos de servicio del sitio web y usa este script de manera responsable.

## Estructura del Proyecto

- `main.py`: Script principal que realiza el scraping.

## Salida

El archivo CSV generado tendrá las siguientes columnas:

- **Capitulo**: Número del capítulo.
- **Punto**: Número del punto dentro del capítulo.
- **Texto**: Contenido del punto.

## Autor

Proyecto creado por Kurisari.

## Licencia

Este proyecto es de uso personal. Verifica los derechos de autor del contenido extraído y respeta las leyes aplicables.
