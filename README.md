# Sistema de Inventario - Material Escolar y Oficina

Proyecto web Django para la gestión de inventario de artículos escolares y de oficina. Control de productos, categorías y proveedores con autenticación y roles.

## Requisitos

- Python 3.10+
- pip

## Instalación

```bash
# Clonar el repositorio
git clone <url-del-repositorio>
cd inventario

# Crear y activar entorno virtual
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# Instalar dependencias
pip install django

# Migrar base de datos
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Ejecutar servidor
python manage.py runserver
```

## Usuarios de prueba

| Rol       | Usuario  | Contraseña  |
|-----------|----------|-------------|
| Admin     | admin    | admin123    |
| Regular   | usuario  | usuario123  |

## Roles y permisos

- **Anónimo**: solo puede ver el listado de productos, categorías y proveedores.
- **Usuario autenticado**: puede crear y editar registros.
- **Staff / Superusuario**: puede eliminar registros.

## Estructura del proyecto

```
inventario/
├── inventario/              # Aplicación principal
│   ├── models.py            # 3 modelos: Producto, Categoria, Proveedor
│   ├── views.py             # Vistas CRUD con protección por roles
│   ├── forms.py             # ModelForms con Bootstrap
│   ├── urls.py              # Rutas de la aplicación
│   ├── admin.py             # Registro de modelos en admin
│   └── templates/           # Plantillas HTML con Bootstrap 5
├── sistema_inventario/      # Configuración del proyecto
│   ├── settings.py
│   └── urls.py              # Rutas globales (admin, auth, app)
└── manage.py
```

## Tecnologías

- Django 5.2
- SQLite3
- Bootstrap 5.3
