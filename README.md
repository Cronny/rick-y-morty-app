# Rick and Morty Cards App

## Como correr el desarrollo

### 1. Backend (Flask)

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/app.py
```

Backend disponible en:
- http://127.0.0.1:5000

### 2. Frontend (HTML + JS)

En otra terminal:

```bash
cd frontend
python3 -m http.server 5500
```

Frontend disponible en:
- http://127.0.0.1:5500

## Decisiones técnicas
### Arquitectura
Decidí separar el backend en controlador y servicio.
El controlador se encarga de:
- la validación de la entrada del usuario
- la respuesta HTTP que arroja el servicio
El servicio, por su parte, se encarga de:
- llamar a la API externa
- encapsular la lógica de la aplicación

Esto con el objetivo de mantener buenas prácticas y separar adecuadamente las
responsabilidades; lo cual, además, me facilitó el desarrollo.

### CORS
Configure el CORS para que el backend acepte solo peticiones del frontend 
(`http://127.0.0.1:5500`). Al ser una aplicación 'de juguete' realmente no
hubiera peligrado nada si dejaba el CORS global, pero preferí hacer lo que
haría en un proyecto serio.

### Caché
Implemente un caché básico, que guarda la información (por 5 minutos) de las
búsquedas hechas. La info se guarda en un diccionario y, antes de hacer una
petición a la API externa se checa que no exista en ese diccionario.

### Validación
En el controlador validó la entrada del usuario antes de pasarla al servicio:
- no puede estar vacia
- no puede tener mas de 50 caracteres
- solo acepta caracteres alfanuméricos y `.`, `-`
Esto para tener una primera y sencilla barrera para entradas maliciosas. Esos
caracteres alfanuméricos los agregué porque vi que eran comunes en los nombres
de los personajes. 

El servicio asume que todo lo que le llegue ya sera una entrada correcta; como 
cualquier llamada a este servicio actualmente debe pasar por el controlador es
seguro asumir eso. 

### Grid en carrusel
Preferí no mostrar un grid estatico y hacerlo un poco dinamico. La página muestra
la información en una tipo carta de TCG. En la pantalla se muestran 3 cartas
a la vez (una principal y las dos adyacentes) y hay botones a los lados para poder
ver la siguiente o anterior carta.

### Script para obtener informacion especifica
Para poder implementar la lógica de la rareza de las cartas tuve que saber las
diferentes especies, tipos y locaciones que hay en la información de los
personajes. Para esto desarrollé un script que me muestra listas con esos datos.

## Screenshots
![Busqueda exitosa](/ss/ss1.png "Caso exitoso")

![Busqueda erronea](/ss/ss2.png "Caso error")


## Breve explicación y mejoras futuras
La aplicación muestra la información de los personajes, en un estilo tipo
cartas de TCG.
Estas cartas cuentan con una rareza y una puntuación, ambas
calculadas a partir del origen, tipo, raza, locación y estatus del personaje.
Las rarezas de los personajes se pueden ver en el color de su carta (gris, verde,
morado o dorado) y su puntuación en las estrellas que tienen en la parte 
superior.
Al pasar el mouse por la carta principal se puede ver un efecto reflectante.

### Mejoras futuras
- Implementar paginación
- Mejorar caché
- Mejorar los efectos al hacer hover a las cartas
- Mejorar diseño de la página
- Agregar la info de poder/defensa de las cartas para hacerlo mas realista
- Agregar lógica para mostrar todas las cartas (sin filtro)
- Mejorar calidad de imagenes (sin afectar la velocidad de la pagina)