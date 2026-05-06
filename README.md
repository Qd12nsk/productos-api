# Productos API

API REST para gestión de productos construida con **Flask**, **MySQL** y documentada con **Swagger**.

## Endpoints disponibles

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/api/productos` | Lista todos los productos |
| GET | `/api/productos/{id}` | Obtiene un producto por ID |
| POST | `/api/productos` | Crea un nuevo producto |
| PUT | `/api/productos/{id}` | Actualiza un producto completo |
| PATCH | `/api/productos/{id}` | Actualización parcial de un producto |
| DELETE | `/api/productos/{id}` | Elimina un producto |

Documentación interactiva Swagger disponible en: `http://localhost:5000/docs/`

---

## Requisitos previos

- Python 3.10 o superior
- MySQL 8.0 o superior (o MariaDB 10.6+)
- pip

---

## Instalación y ejecución

### 1. Clonar o descargar el proyecto

```bash
cd backend
```

### 2. Crear el entorno virtual

**Windows (PowerShell):**
```powershell
python -m venv venv
```

**macOS / Linux:**
```bash
python3 -m venv venv
```

### 3. Activar el entorno virtual

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

> Si aparece error de permisos en PowerShell ejecuta primero:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 5. Configurar la base de datos MySQL

Conéctate a MySQL y ejecuta:

```sql
CREATE DATABASE IF NOT EXISTS productos_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
```

O usa el script incluido:

```bash
mysql -u root -p < init_db.sql
```

### 6. Configurar variables de entorno

Copia el archivo de ejemplo y edítalo con tus credenciales:

```bash
# Windows
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

Edita `.env` con tus datos:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=tu_contraseña
DB_NAME=productos_db
```

### 7. Ejecutar la aplicación

```bash
python run.py
```

La API estará disponible en: **http://localhost:5000**

---

## Uso de la API

### Crear un producto (POST)

```bash
curl -X POST http://localhost:5000/api/productos \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Laptop Gaming",
    "descripcion": "Laptop de alto rendimiento",
    "precio": 1299.99,
    "stock": 10
  }'
```

### Listar productos (GET)

```bash
curl http://localhost:5000/api/productos
```

### Obtener producto por ID (GET)

```bash
curl http://localhost:5000/api/productos/1
```

### Actualizar producto completo (PUT)

```bash
curl -X PUT http://localhost:5000/api/productos/1 \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Laptop Gaming Pro",
    "descripcion": "Versión actualizada",
    "precio": 1499.99,
    "stock": 5
  }'
```

### Actualización parcial (PATCH)

```bash
curl -X PATCH http://localhost:5000/api/productos/1 \
  -H "Content-Type: application/json" \
  -d '{"precio": 999.99}'
```

### Eliminar producto (DELETE)

```bash
curl -X DELETE http://localhost:5000/api/productos/1
```

---

## Estructura del proyecto

```
backend/
├── app/
│   ├── __init__.py        # Factory de la app Flask + Swagger
│   ├── config.py          # Configuración desde variables de entorno
│   ├── extensions.py      # Instancias de SQLAlchemy y Marshmallow
│   ├── models/
│   │   └── product.py     # Modelo ORM de Producto
│   ├── schemas/
│   │   └── product.py     # Schemas de serialización/validación
│   └── routes/
│       └── products.py    # Endpoints CRUD con docs Swagger
├── venv/                  # Entorno virtual (no versionado)
├── .env                   # Variables de entorno (no versionado)
├── .env.example           # Plantilla de variables de entorno
├── .gitignore
├── init_db.sql            # Script SQL de inicialización
├── requirements.txt       # Dependencias Python
├── run.py                 # Punto de entrada de la aplicación
└── README.md
```
