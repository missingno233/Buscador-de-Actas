**1. Título y integrantes**

Equipo: Bláel
Integrantes: Oscar Bladimir Sañudo Martínez, Gael Gonzalez Guerrero

**2. Descripción del sistema**
Este proyecto se encarga de entrar a las URLs  semilla y localizar las actas en la página web [Facultad interdisciplinaria de ingeniería](https://fi-ing.unison.mx/historial-de-acuerdos-de-sesiones-del-h-consejo-divisional-de-ingenieria-2018-2023/), obteniendo las diferentes actas en formato PDF. 

Una vez encontradas son descargadas, indexadas permitiendo buscar dentro de los documentos indexados una palabra en específico mediante búsqueda aproximada, lo que significa que no es necesario escribir una palabra o frase de manera exacta, basta con escribir lo que recuerdes de la palabra o frase para ser encontrada. 

El código muestra mediante una aplicación web hecha con Flask un porcentaje de similitud, en qué página se encuentra la palabra y permite abrir el PDF con un solo clic. Como requisito, dentro del código existe una carpeta la cual contiene tanto la base de datos del texto extraído de las actas, como las mismas actas en formato PDF.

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

**4. Uso, paso a paso**

- El orden de los comandos importa. ¿Cuál va primero, cuál después, y qué imprime cada uno al terminar?
	1. **Recopilación de descargas:** se ejecuta primero en **scraper.py** porque necesitas tener los archivos PDF locales y su registro inicial antes de indexarlos. Imprime el avance de las distintas descargas, manejo de errores o enlaces omitidos, y un resumen/conteo de documentos descargados u omitidos al finalizar.
	2. **Extracción, indexación y recopilación de contenido:** esto se encuentra en la carpeta de **indexer.py** y va después de descargar para leer los PDFs nuevos o pendientes, guardar su texto en "data/actas.db" y reportar PDFs sin texto extraíble si aplica. Imprime el progreso de indexación y un resumen final de actas indexadas la cual se verifica en indexer.py.
	3. **Inicialización del buscador web:** se encuentra en **app.py** y se ejecuta al final del todo, ya que las búsquedas se hacen contra el índice persistente en "data/actas.db" sin volver a ejecutar el _scraper_ en cada consulta. Imprime la información obtenida del servidor flask.
- Cómo se agrega una URL nueva.
	1. **Desde "Agregar URL":** en la pagina web desde la opción agregar URL, puedes introducir la URL de la cual deseas extraer información extra, la aplicación la guarda en la configuración "data/urls.json" sin tocar código y te permite desplegar la actualización de la URL desde ahí mismo.
	2. **Editando el archivo `data/urls.json` manualmente:** abres "data/urls.json", agregas la nueva dirección URL dentro de la estructura JSON de fuentes manteniendo el formato válido y guardas el archivo para que las siguientes ejecuciones del _scraper_ la tomen en cuenta.
- Cómo se incorporan actas nuevas y qué pasa si vuelven a correr el scraper.
	una vez agregada la URL nueva o se hayan publicado nuevos documentos PDF en la fuente agregada por defecto, vuelves a ejecutar el proceso de descarga **scraper.py** o desde la interfaz y después el de indexación **indexer.py** para que se incorporen solo los documentos nuevos al almacenamiento y la base de datos. Al volver a ejecutar el scraper el sistema verifica el registro persistente y la existencia local de cada documento, por lo que omite los PDFs ya descargados y no genera duplicados o sobrescribe aquellos documentos distintos cuyos nombres son iguales.

**4.1 Qué páginas se usan como fuente**

- La fuente principal utilizada en este proyecto proviene de la URL "https://fi-ing.unison.mx/actas/" la cual es la pagina de actas de la facultad interdisciplinaria de ingeniería, esta se puede encontrar en la sección de (data/urls.json) así como todas las actas que se pueden agregar manualmente mediante la pagina, es recomendable utilizar mas actas además de la proporcionada por la pagina principal debido a que esta prioriza avisos generales, noticias o convocatorias, si deseas agilizar el proceso agregar la URL principal del departamento correspondiente podría ayudar a evitar búsquedas innecesarias e incluso puede que la información que estés buscando no este disponible o al alcance de la URL proporcionada por la pagina principal, lo cual para esto, deberías agregar la URL al sitio necesario.

**5. Almacenamiento y control de archivos**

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

**7. Limitaciones conocidas**

- PDFs escaneados sin texto: ¿qué pasa con ellos? Cuando un PDF sin texto es escaneado por el programa, este regresara texto, en primera instancia, el archivo se escanea, se descarga y guarda pero no se toma en cuenta al buscar una palabra, es decir, no queda indexado, pero, esto se puede solucionar si antes se pasa por un proceso de OCR.
- El filtro por palabras clave: ¿qué ventaja y qué riesgo tiene? 
	Ventaja:
		Es mucho mas rápido, ya que nos permite filtrar grandes cantidades de información, buscando en base a una palabra sin necesidad de leer todo el documento, además que nos muestra con precisión en que documento y pagina esta.
	Desventaja:
		Este método puede dejar de lado información relevante, ya que si el acta habla del mismo tema usando sinónimos, siglas o una redacción distinta a la habitual. El buscador puede ignorar completamente el documento aunque la información descrita sea relevante para el tema o la investigación.
- La búsqueda recorre todo el texto cada vez: ¿qué implica con muchas actas? Evaluar el texto indexado es rápido y conciso, sin embargo solo funciona bien a escala pequeña o mediana, debido a que con muchas actas implica tiempos de respuesta más lentos y un incremento de CPU/memoria al tener que revisar más contenido en cada búsqueda. 

**8. Extras implementados**

- Todo lo que hicieron además de lo mínimo, como el tema oscuro y el arbolito. Anota el que sea más relevante para la evaluación.
```
- Console.WriteLine()
```