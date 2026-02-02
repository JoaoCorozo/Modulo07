# Alke Wallet - Websolutions Platform

Proyecto final del Módulo 7: Desarrollo Web con Django.
Este proyecto es una billetera digital que permite gestionar Clientes, Cuentas y Transacciones.

## Características

- **Modelo de Datos Robustos**: Clientes, Cuentas y Transacciones con relaciones y validaciones.
- **Operaciones CRUD**: Interfaz web para crear, leer, actualizar y eliminar Clientes.
- **Consultas Avanzadas**: Scripts de verificación de consultas con filtros, anotaciones y SQL crudo.
- **Administración**: Panel de administración de Django configurado.
- **Autenticación**: Login y Logout predeterminados.
- **Base de Datos**: SQLite para desarrollo, preparada para PostgreSQL en producción.

## Requisitos

- Python 3.x
- Django 5.x+

## Instalación y Ejecución

1. **Clonar el repositorio** (si aplica) o descargar el código.
2. **Crear entorno virtual**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Mac/Linux
   .\venv\Scripts\activate   # Windows
   ```
3. **Instalar dependencias**:
   ```bash
   pip install django
   ```
4. **Ejecutar migraciones**:
   ```bash
   cd websolutions_platform
   python manage.py migrate
   ```
5. **Crear superusuario** (opcional para admin):
   ```bash
   python manage.py createsuperuser
   ```
6. **Ejecutar servidor**:
   ```bash
   python manage.py runserver
   ```
7. Abrir en navegador: `http://127.0.0.1:8000/`

## Estructura del Proyecto

- `websolutions_platform/`: Configuración principal.
- `gestion/`: Aplicación principal.
    - `models.py`: Definición de datos.
    - `views.py`: Lógica de vistas (CBV).
    - `urls.py`: Rutas de la app.
    - `templates/`: Plantillas HTML con Bootstrap.
- `verify_queries.py`: Script para demostrar consultas avanzadas (Lección 4).

## Consultas Personalizadas

Para verificar las consultas avanzadas requeridas en el módulo, ejecutar:
```bash
python verify_queries.py
```
Esto demostrará:
- CRUD programático.
- Filtros (`filter`, `exclude`).
- Anotaciones (`annotate`).
- Consultas Raw SQL (`raw()`).
