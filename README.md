# ViajaChile — Gestión de viajes y turismo

Aplicación desarrollada con Django y Django REST Framework para explorar y
administrar destinos, categorías, paquetes turísticos, viajeros, reservas y
reseñas. Incluye una interfaz web con CRUD basado en vistas genéricas de Django,
además de una API REST.

## Contenido

- [Modelo de datos](#modelo-de-datos)
- [Tecnologías y estructura](#tecnologías-y-estructura)
- [Instalación](#instalación)
- [Configuración](#configuración)
- [Base de datos y ejecución](#base-de-datos-y-ejecución)
- [Interfaz web y CRUD](#interfaz-web-y-crud)
- [API REST](#api-rest)
- [Reglas de negocio](#reglas-de-negocio)

## Modelo de datos

```text
Destino ──< PaqueteTuristico >── Categoria
   │
   └──< Resena >── Viajero ──< Reserva >── PaqueteTuristico
```

| Modelo | Descripción | Campos principales |
| --- | --- | --- |
| `Destino` | Lugar disponible para visitar | `nombre`, `ciudad`, `pais`, `descripcion`, `mejor_epoca` |
| `Categoria` | Tipo de experiencia turística | `nombre`, `descripcion` |
| `PaqueteTuristico` | Oferta con destino, precio y duración | `nombre`, `destino`, `categoria`, `precio`, `duracion_dias`, `max_personas` |
| `Viajero` | Persona que realiza reservas | `nombre`, `correo`, `telefono`, `nacionalidad` |
| `Reserva` | Reserva de un paquete por un viajero | `viajero`, `paquete`, `fecha_inicio`, `cantidad_personas`, `precio_total`, `estado` |
| `Resena` | Opinión de un viajero sobre un destino | `destino`, `viajero`, `puntuacion`, `comentario` |

## Tecnologías y estructura

- Python, Django y Django REST Framework.
- MySQL como base de datos principal; SQLite disponible para desarrollo y pruebas.
- Variables de entorno configuradas con `python-decouple`.

```text
IEI_N4_C3-main/
├── manage.py
├── requirements.txt
├── .env.example
├── sql/                       # Scripts para configurar MySQL
├── drf/                       # Configuración del proyecto Django
└── incidencias/               # Aplicación de viajes y turismo
    ├── fixtures/
    ├── migrations/
    ├── templates/
    ├── forms.py                # ModelForms del CRUD web
    ├── models.py
    ├── serializers.py
    ├── test_web_crud.py        # Pruebas del CRUD web
    ├── tests.py                # Pruebas de API y páginas
    ├── urls.py                 # Rutas de la API
    ├── web_urls.py             # Rutas del CRUD web
    ├── web_views.py            # Vistas web basadas en clases
    └── views.py                # Vistas de portada y API
```

El nombre interno `incidencias` se conserva para mantener compatible la
configuración de Django. Los modelos, rutas y textos visibles corresponden al
dominio de viajes y turismo.

## Instalación

Desde PowerShell, en la carpeta raíz del proyecto:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
# Si PowerShell bloquea la activación:
# Set-ExecutionPolicy Bypass -Scope CurrentUser

python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Configuración

Configura las variables en un archivo `.env` en la raíz del proyecto. Puedes
tomar `.env.example` como referencia y adaptar sus valores al entorno local.
No publiques contraseñas ni claves secretas.

```dotenv
SECRET_KEY=replace-with-a-generated-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DB_ENGINE=mysql
DB_NAME=turismo_db
DB_USER=turismo_user
DB_PASSWORD=replace-with-your-database-password
DB_HOST=localhost
DB_PORT=3306
```

Para trabajar sin un servidor MySQL, establece `DB_ENGINE=sqlite`. En ese modo
Django utiliza `db.sqlite3` en la raíz del proyecto.

## Base de datos y ejecución

### MySQL

Ejecuta los scripts SQL en orden con un usuario administrador de MySQL:

```powershell
Get-Content sql\01_crear_base_datos.sql | mysql -u root -p
Get-Content sql\02_crear_usuario.sql | mysql -u root -p
Get-Content sql\03_asignar_permisos.sql | mysql -u root -p
```

Los scripts crean la base `turismo_db` y el usuario `turismo_user`. Asegúrate de
que los datos de conexión de `.env` coincidan con la configuración de MySQL.

### Migraciones, datos de ejemplo y servidor

Con el entorno virtual activado y `.env` configurado:

```powershell
python manage.py migrate
python manage.py loaddata datos_turisticos
python manage.py createsuperuser
python manage.py runserver
```

Abre <http://127.0.0.1:8000/> para acceder a la aplicación. La migración que
reemplaza el esquema anterior de incidencias elimina sus tablas y datos; respalda
la base antes de migrar si necesitas conservar esa información.

### Pruebas

```powershell
python manage.py test
```

Para ejecutar las pruebas con SQLite en PowerShell sin cambiar `.env`:

```powershell
$env:DB_ENGINE = "sqlite"
python manage.py test
```

## Interfaz web y CRUD

La portada pública está en `/`. El menú permite navegar por los listados y cada
entidad cuenta con operaciones de listar, ver detalle, crear, editar y eliminar.
La eliminación solicita confirmación y los registros con dependencias protegidas
no se borran.

| Entidad | Listado |
| --- | --- |
| Categorías | `/gestion/categorias/` |
| Destinos | `/gestion/destinos/` |
| Viajeros | `/gestion/viajeros/` |
| Paquetes turísticos | `/gestion/paquetes/` |
| Reservas | `/gestion/reservas/` |
| Reseñas | `/gestion/resenas/` |

Los formularios personalizados basados en `ModelForm` están en
`incidencias/forms.py`; las vistas CBV, en `incidencias/web_views.py`; y las
rutas correspondientes, en `incidencias/web_urls.py`.

### Evidencias de funcionamiento

Con el servidor ejecutándose y los datos de ejemplo cargados, toma capturas de:

1. La portada y el menú de navegación.
2. Un listado que muestre registros.
3. El detalle de un registro.
4. Los formularios de creación y edición.
5. La confirmación previa a la eliminación.
6. El resultado de una operación CRUD.

Procura que en cada captura se vea la URL del navegador y el contenido o resultado
que demuestra el funcionamiento.

## API REST

La API tiene como prefijo `http://127.0.0.1:8000/api/`. Con `DEBUG=True`, la
interfaz navegable de Django REST Framework está disponible en esa ruta.

| Recurso | Lista / Crear | Detalle / Editar / Eliminar |
| --- | --- | --- |
| Destinos | `/api/destinos/` | `/api/destinos/{id}/` |
| Categorías | `/api/categorias/` | `/api/categorias/{id}/` |
| Paquetes turísticos | `/api/paquetes/` | `/api/paquetes/{id}/` |
| Viajeros | `/api/viajeros/` | `/api/viajeros/{id}/` |
| Reservas | `/api/reservas/` | `/api/reservas/{id}/` |
| Reseñas | `/api/resenas/` | `/api/resenas/{id}/` |

Todos los recursos ofrecen `GET`, `POST`, `PUT`, `PATCH` y `DELETE`.

Filtros disponibles:

- `/api/destinos/?pais=Chile&ciudad=Puerto`
- `/api/paquetes/?destino=1&categoria=2`
- `/api/reservas/?viajero=1&estado=confirmada`

Ejemplo para crear un paquete:

```http
POST /api/paquetes/
Content-Type: application/json

{
  "nombre": "Aventura Patagonia",
  "descripcion": "Ruta guiada por los senderos del parque.",
  "destino": 1,
  "categoria": 1,
  "precio": "795000.00",
  "duracion_dias": 5,
  "max_personas": 8
}
```

Ejemplo para crear una reserva:

```http
POST /api/reservas/
Content-Type: application/json

{
  "viajero": 1,
  "paquete": 1,
  "fecha_inicio": "2027-01-15",
  "cantidad_personas": 2
}
```

La respuesta de la reserva incluye `precio_total`, calculado por la API.

## Reglas de negocio

- El precio total de una reserva se calcula como el precio por persona
  multiplicado por la cantidad de personas.
- Una reserva no puede superar la capacidad máxima del paquete.
- La puntuación de una reseña debe estar entre 1 y 5.
- Un viajero solo puede publicar una reseña por destino.
- No se puede eliminar un destino con paquetes, una categoría con paquetes, un
  paquete con reservas ni un viajero con reservas. La API responde
  `409 Conflict` cuando la eliminación está protegida.
