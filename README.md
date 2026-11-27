**1. Título y integrantes**

Equipo: Bláel
Integrantes: Oscar Bladimir Sañudo Martínez, Gael Gonzalez Guerrero

**2. Descripción del sistema**
Este proyecto se encarga de entrar a las URLs  semilla y localizar las actas en la página web [Facultad interdisciplinaria de ingeniería](https://fi-ing.unison.mx/historial-de-acuerdos-de-sesiones-del-h-consejo-divisional-de-ingenieria-2018-2023/), obteniendo las diferentes actas en formato PDF. 

Una vez encontradas son descargadas, indexadas permitiendo buscar dentro de los documentos indexados una palabra en específico mediante búsqueda aproximada, lo que significa que no es necesario escribir una palabra o frase de manera exacta, basta con escribir lo que recuerdes de la palabra o frase para ser encontrada. 

El código muestra mediante una aplicación web hecha con Flask un porcentaje de similitud, en qué página se encuentra la palabra y permite abrir el PDF con un solo clic. Como requisito, dentro del código existe una carpeta la cual contiene tanto la base de datos del texto extraído de las actas, como las mismas actas en formato PDF.

**3. Instalación**
El proyecto utiliza la versión 3.13.4 de Python. Para preparar su equipo siga las instrucciones:
	**Creación de ambiente virtual**
	1. Asegúrese de estar en el directorio del proyecto.
		1.1 Abra la carpeta donde se encuentra el proyecto
		1.2 Manteniendo presionada la tecla `Shift` dé clic derecho dentro de la carpeta del proyecto
		1.3 Seleccione la opción de `Abrir en Terminal` esto abrirá una terminal de PowerShell
		1.4 Una vez en la terminal ejecute el comando 
		`python -m venv .venvActas` 
		1.5 Por último active el entorno primero ejecute
		`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
		e inmediatamente después ejecute este comando
		`.\.venvActas\Scripts\Activate.ps1` 
		al seguir los pasos podrá ver la leyenda (.venvActas) en la terminal
	**Instalación de dependencias**
	2. Ya creado el ambiente de desarrollo ejecute el siguiente comando 
		`python -m pip install -r requirements.txt`
		2.1 El comando anterior a veces falla y no logra instalar las dependencias. En ese caso ejecute este comando 
		`python -m pip install flask requests beautifulsoup4 Levenshtein pypdf`
	**Selección del intérprete de VS Code**
	3. Dentro de Visual Studio Code presione `Ctrl + Shift + P` y escriba **Python: Select Interpreter** y elija la opción `.\.venvActas\Scripts\python.exe` 
	**Correr el programa**
	4. Una vez realizados los pasos anteriores, abra una terminal dentro de VS Code y escriba el comando
		 `python app.py`

- ¿Qué versión de Python usan?
- ¿Cómo se crea y activa el entorno virtual en Windows? (ustedes usan `.venvActas`)
- ¿Qué comando instala las dependencias desde `requirements.txt`?

**4. Uso, paso a paso**

- El orden de los comandos importa. ¿Cuál va primero, cuál después, y qué imprime cada uno al terminar?
- Cómo se agrega una URL nueva: tanto desde "Administrar fuentes" en la página como editando `data/urls.json`.
- Cómo se incorporan actas nuevas y qué pasa si vuelven a correr el scraper (no deben duplicarse).

**4.1 Qué páginas se usan como fuente**

- Las semillas actuales y por qué elegieron esas. Piensa en cómo le explicarías a otra persona por qué no basta la página principal.

**5. Almacenamiento y control de archivos**

- ¿Qué hay en la carpeta `data/`?
- ¿Qué guarda la base de datos y qué tablas tiene?
- ¿Cómo evitan descargar dos veces el mismo PDF, y cómo evitan que dos archivos distintos con el mismo nombre se sobrescriban? Revisa en `scraper.py` cómo se arma el nombre del archivo y qué campo es único en la tabla.

**6. Criterio de similitud y orden**

- Esta es la sección que el proyecto pide documentar. Contesta con tus palabras:
    - ¿Qué pasa si la palabra aparece completa?
    - ¿Qué hacen con Levenshtein cuando no aparece?
    - ¿Cuál es el umbral y qué descarta?
    - ¿Cómo se ordenan los resultados?

**7. Limitaciones conocidas**

- PDFs escaneados sin texto: ¿qué pasa con ellos?
- El filtro por palabras clave: ¿qué ventaja y qué riesgo tiene?
- La búsqueda recorre todo el texto cada vez: ¿qué implica con muchas actas?

**8. Extras implementados**

- Todo lo que hicieron además de lo mínimo, como el tema oscuro y el arbolito. Anota el que sea más relevante para la evaluación.