# 1. Título: Buscador de actas

- **Equipo:** Bláel
- **Integrantes:** Oscar Bladimir Sañudo Martínez, Gael Gonzalez Guerrero

## 2. Descripción del sistema

Este proyecto se encarga de entrar a las URLs semilla y localizar las actas en la página web de la [Facultad Interdisciplinaria de Ingeniería](https://fi-ing.unison.mx/historial-de-acuerdos-de-sesiones-del-h-consejo-divisional-de-ingenieria-2018-2023/), obteniendo los distintos documentos en formato PDF.

Una vez localizados, los archivos se descargan y se indexan para permitir buscar una palabra o frase específica mediante **búsqueda aproximada**. Esto significa que no es necesario escribir el término exacto: basta con ingresar lo que recuerdes de la palabra o frase para encontrar coincidencias.

<<<<<<< HEAD
**3. Instalación**
El proyecto utiliza la versión 3.13.4 de Python. Para preparar su equipo, siga las instrucciones:

### Creación de ambiente virtual

1. Asegúrese de estar en el directorio del proyecto:
   - **1.1** Abra la carpeta donde se encuentra el proyecto.
   - **1.2** Manteniendo presionada la tecla `Shift`, dé clic derecho dentro de la carpeta del proyecto.
   - **1.3** Seleccione la opción **Abrir en Terminal**; esto abrirá una terminal de PowerShell.
   - **1.4** Una vez en la terminal, ejecute el comando:

     ```powershell
     python -m venv .venvActas
     ```

   - **1.5** Por último, active el entorno. Primero ejecute:

     ```powershell
     Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
     ```

     e inmediatamente después ejecute este comando:

     ```powershell
     .\.venvActas\Scripts\Activate.ps1
     ```

     Al seguir los pasos podrá ver la leyenda `(.venvActas)` en la terminal.

### Instalación de dependencias

2. Ya creado el ambiente de desarrollo, ejecute el siguiente comando:

   ```powershell
   python -m pip install -r requirements.txt
   ```

   - **2.1** El comando anterior a veces falla y no logra instalar las dependencias. En ese caso, ejecute este comando:

     ```powershell
     python -m pip install flask requests beautifulsoup4 Levenshtein pypdf
     ```

### Selección del intérprete de VS Code

3. Dentro de Visual Studio Code, presione `Ctrl + Shift + P`, escriba **Python: Select Interpreter** y elija la opción `.\.venvActas\Scripts\python.exe`.

### Correr el programa

4. Una vez realizados los pasos anteriores, abra una terminal dentro de VS Code y escriba el comando:

   ```powershell
   python app.py
   ```
=======
Mediante una aplicación web desarrollada con **Flask**, el sistema muestra un porcentaje de similitud, indica en qué página del documento aparece el término y permite abrir el PDF con un solo clic. Como requisito de funcionamiento, el proyecto utiliza una carpeta donde se almacenan tanto la base de datos con el texto extraído como los propios archivos PDF.

## 3. Instalación
>>>>>>> 95afd9de6856837e3c9f6038a2fc952ae35c04a5

El proyecto utiliza la versión **3.13.4** de Python. Para preparar su equipo, siga las instrucciones:

### Creación de ambiente virtual

1. Asegúrese de estar en el directorio del proyecto:
   - **1.1** Abra la carpeta donde se encuentra el proyecto.
   - **1.2** Manteniendo presionada la tecla `Shift`, dé clic derecho dentro de la carpeta del proyecto.
   - **1.3** Seleccione la opción **Abrir en Terminal**; esto abrirá una terminal de PowerShell.
   - **1.4** Una vez en la terminal, ejecute el comando:

     ```powershell
     python -m venv .venvActas
     ```

   - **1.5** Por último, active el entorno. Primero ejecute:

<<<<<<< HEAD
- ¿Qué hay en la carpeta `data/`?
	contiene los archivos necesarios del proyecto, aquellos como el catalogo de URLs el cual es perteneciente a (data/urls.json), la base de datos con el texto que se extrae de las actas perteneciente a data/actas.db y la carpeta donde se almacenan los PDFs que han sido descargados.
- ¿Qué guarda la base de datos y qué tablas tiene?
	guarda los registros de documentos y el contenido indexado a estos, como pueden ser nombre del PDF, enlace, ruta local etc,
- ¿Cómo evitan descargar dos veces el mismo PDF, y cómo evitan que dos archivos distintos con el mismo nombre se sobrescriban? Revisa en `scraper.py` cómo se arma el nombre del archivo y qué campo es único en la tabla.

**6. Criterio de similitud y orden**
La manera en la que funciona la búsqueda es la siguiente:
1. Antes de comparar se "normaliza"
	Para buscar adecuadamente tenemos que eliminar los acentos de las palabras tanto de las actas como en la consulta, esto hace que "Otorrinolaringólogo" sea igual a "Otorrinolaringologo".
2.   Si la palabra o frase aparece completa -> 100%
	Dentro de la fase de pruebas del software, intenté buscar la palabra "palo" esperando que no hubieran resultados, sorprendentemente el código encontró muchas coincidencias dando falsos positivos. El código decía que la palabra "palo" y el apellido "Palomares" eran 100% similares. Después de corregirlo si una palabra aparece dentro de otra da algo cercano a un 80%.
3. ¿No aparece? Prueba Levenshtein
	Levenshtein nos ayuda a identificar cuantas modificaciones necesita una palabra para convertirse en la palabra que estamos buscando. Existe una variable dentro del algoritmo que se llama ratio el cual nos devuelve un valor entre 0 y 1, donde 1 es idéntico. Por ejemplo "feria" y "fiera".
4.  Umbral
	Cuando buscamos una palabra, dejamos un threshold de 65% de parecido con las palabras que encontramos dentro de actas.db
5. Orden
	Como requisito del proyecto debemos ordenar de mayor a menor porcentaje de similitud, en dado caso que dos resultados sean iguales, se decide sobre el nombre del archivo.
- Esta es la sección que el proyecto pide documentar. Contesta con tus palabras:
    - ¿Qué pasa si la palabra aparece completa?
    - ¿Qué hacen con Levenshtein cuando no aparece?
    - ¿Cuál es el umbral y qué descarta?
    - ¿Cómo se ordenan los resultados?
=======
     ```powershell
     Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
     ```

     e inmediatamente después ejecute este comando:
>>>>>>> 95afd9de6856837e3c9f6038a2fc952ae35c04a5

     ```powershell
     .\.venvActas\Scripts\Activate.ps1
     ```

     Al seguir estos pasos podrá ver la leyenda `(.venvActas)` en la terminal.

### Instalación de dependencias

<<<<<<< HEAD
- Todo lo que hicieron además de lo mínimo, como el tema oscuro y el arbolito. Anota el que sea más relevante para la evaluación.
```
- Console.WriteLine()
```
=======
2. Ya creado el ambiente de desarrollo, ejecute el siguiente comando:

   ```powershell
   python -m pip install -r requirements.txt
   ```

   - **2.1** El comando anterior a veces falla y no logra instalar las dependencias. En ese caso, ejecute este comando:

     ```powershell
     python -m pip install flask requests beautifulsoup4 Levenshtein pypdf
     ```

### Selección del intérprete de VS Code

3. Dentro de Visual Studio Code, presione `Ctrl + Shift + P`, escriba **Python: Select Interpreter** y elija la opción `.\.venvActas\Scripts\python.exe`.

### Correr el programa

4. Una vez realizados los pasos anteriores, abra una terminal dentro de VS Code y escriba el comando:

   ```powershell
   python app.py
   ```

## 4. Uso, paso a paso

### Orden de ejecución y salida al finalizar

El orden de los comandos importa porque cada etapa depende de la anterior:

1. **Recopilación de descargas (`scraper.py`):** Se ejecuta primero para obtener los archivos PDF locales y su registro inicial antes de indexarlos. Imprime el avance de las distintas descargas, el manejo de errores o enlaces omitidos y un resumen o conteo de documentos descargados y omitidos al finalizar.
2. **Extracción e indexación (`indexer.py`):** Se ejecuta después de descargar para leer los PDFs nuevos o pendientes, guardar su texto en `data/actas.db` y reportar PDFs sin texto extraíble si aplica. Imprime el progreso de indexación y un resumen final de actas indexadas.
3. **Inicialización del buscador web (`app.py`):** Se ejecuta al final, ya que las búsquedas se realizan contra el índice persistente en `data/actas.db` sin volver a ejecutar el *scraper* en cada consulta. Imprime la información obtenida del servidor Flask.

### Cómo agregar una URL nueva

1. **Desde "Agregar URL":** En la página web, desde la opción correspondiente, puedes introducir la URL de la cual deseas extraer información extra. La aplicación la guarda en `data/urls.json` sin tocar código y te permite desplegar la actualización desde ahí mismo.
2. **Editando `data/urls.json` manualmente:** Abres `data/urls.json`, agregas la nueva dirección URL dentro de la estructura JSON de fuentes manteniendo un formato válido y guardas el archivo para que las siguientes ejecuciones del *scraper* la tomen en cuenta.

### Incorporación de actas nuevas y reejecución del *scraper*

Una vez agregada la URL nueva o publicados nuevos documentos PDF en una fuente ya registrada, vuelves a ejecutar el proceso de descarga (`scraper.py` o desde la interfaz) y después el de indexación (`indexer.py`) para incorporar solo los documentos nuevos al almacenamiento y a la base de datos.

Al volver a ejecutar el *scraper*, el sistema verifica el registro persistente y la existencia local de cada documento, por lo que omite los PDFs ya descargados y no genera duplicados o sobrescribe aquellos documentos distintos cuyos nombres son iguales.

### 4.1 Qué páginas se usan como fuente

La fuente principal utilizada en este proyecto proviene de la URL `https://fi-ing.unison.mx/actas/` (página de actas de la Facultad Interdisciplinaria de Ingeniería), registrada en `data/urls.json` junto con las URLs agregadas manualmente.

Es recomendable utilizar más fuentes además de la página principal debido a que esta prioriza avisos generales, noticias o convocatorias. Si deseas agilizar el proceso, agregar la URL principal del departamento correspondiente puede ayudar a evitar búsquedas innecesarias e incluso permitir acceder a información que no esté disponible o al alcance desde la URL principal.

## 5. Almacenamiento y control de archivos

- **¿Qué hay en la carpeta `data/`?** Contiene los archivos necesarios del proyecto, como el catálogo de URLs (`data/urls.json`), la base de datos con el texto extraído de las actas (`data/actas.db`) y la carpeta donde se almacenan los PDFs descargados.
- **¿Qué guarda la base de datos y qué tablas tiene?** Guarda los registros de documentos y el contenido indexado de estos (como nombre del PDF, enlace, ruta local, etc.). *[PENDIENTE: indicar nombres exactos de tablas y columnas de `data/actas.db`].*
- **¿Cómo evitan descargar dos veces el mismo PDF y cómo evitan que dos archivos distintos con el mismo nombre se sobrescriban?** *[PENDIENTE: revisar en `scraper.py` cómo se arma el nombre del archivo y qué campo es único en la tabla].*

## 6. Criterio de similitud y orden

La manera en que funciona la búsqueda es la siguiente:

1. **Normalización antes de comparar:** Se eliminan los acentos de las palabras tanto en las actas como en la consulta para buscar adecuadamente; por ejemplo, *"Otorrinolaringólogo"* equivale a *"Otorrinolaringologo"*.
2. **Coincidencia completa y subcadenas:** Si la palabra o frase aparece completa, obtiene `100%`. Durante las pruebas, al buscar *"palo"* aparecían falsos positivos como *"Palomares"* marcados como `100%` similares; tras corregirlo, si una palabra aparece dentro de otra obtiene un valor cercano al `80%`.
3. **Uso de Levenshtein cuando no aparece:** Cuando no hay coincidencia directa, **Levenshtein** permite calcular cuántas modificaciones necesita una palabra para transformarse en la palabra buscada. A partir de su *ratio* (entre `0` y `1`, donde `1` es idéntico, como en *"feria"* y *"fiera"*), se obtiene la similitud aproximada.
4. **Umbral (`threshold`):** Al buscar una palabra, se aplica un umbral del `65%` de parecido respecto a las palabras encontradas en `data/actas.db`.
5. **Orden de resultados:** Los resultados se ordenan de mayor a menor porcentaje de similitud; en caso de empate, se desempata por el nombre del archivo.

### Resumen de criterios en tus palabras

- **¿Qué pasa si la palabra aparece completa?** Se considera una coincidencia exacta y recibe `100%` de similitud (mientras que aparecer contenida dentro de otra palabra da un porcentaje menor, cercano al `80%`, evitando falsos positivos como *"palo"* en *"Palomares"*).
- **¿Qué hacen con Levenshtein cuando no aparece?** Se calcula la similitud mediante el *ratio* de Levenshtein (en escala de `0` a `1`) para medir qué tan parecida es la palabra del documento a la consulta (por ejemplo, *"feria"* frente a *"fiera"*).
- **¿Cuál es el umbral y qué descarta?** El umbral es del `65%` de similitud; cualquier coincidencia por debajo de ese porcentaje se descarta.
- **¿Cómo se ordenan los resultados?** Se ordenan de mayor a menor similitud y, si dos resultados tienen el mismo porcentaje, se ordenan según el nombre del archivo.

## 7. Limitaciones conocidas

- **PDFs escaneados sin texto:** Cuando un PDF sin texto es procesado, no aporta texto extraíble útil para buscar: el archivo puede descargarse y guardarse, pero no queda indexado para búsquedas a menos que pase primero por un proceso de **OCR**.
- **Filtro por palabras clave:**
  - **Ventaja:** Es mucho más rápido para filtrar grandes volúmenes de información sin leer todo el documento y muestra con precisión en qué documento y página aparece el término.
  - **Desventaja:** Puede dejar fuera información relevante si el acta trata el mismo tema usando sinónimos, siglas o una redacción distinta a la consultada.
- **La búsqueda recorre todo el texto cada vez:** Evaluar el texto indexado funciona bien a escala pequeña o mediana, pero con muchas actas implica tiempos de respuesta más lentos y mayor consumo de CPU y memoria al revisar más contenido en cada consulta.
>>>>>>> 95afd9de6856837e3c9f6038a2fc952ae35c04a5
