# Informe de Pruebas y Demostración - Alke Wallet

Este documento resume la validación funcional del proyecto Alke Wallet, cubriendo los requerimientos del Módulo 7.

## 1. Configuración y Base de Datos
- **Proyecto**: `websolutions_platform` creado correctamente.
- **Configuración**: `settings.py` configurado con SQLite (Predeterminado) y referencias a PostgreSQL.
- **Migraciones**: Se crearon y aplicaron migraciones para `Cliente`, `Cuenta`, `Transaccion`.

## 2. Modelo de Datos
Se implementaron los siguientes modelos en `gestion/models.py`:
- `Cliente`: Nombre, Email (Único), Teléfono.
- `Cuenta`: Número (Único), Saldo, Tipo (Ahorro/Corriente), FK a Cliente.
- `Transaccion`: Monto, Tipo (Depósito/Retiro/Transferencia), FK a Cuenta, Fecha.

## 3. Consultas y Manipulación de Datos (Lección 4)
Se creó un script de verificación `verify_queries.py` que demuestra:
- **CRUD Programático**: Creación, Lectura, Actualización y Eliminación de registros vía ORM.
- **Filtros Avanzados**: Uso de `filter()` y `exclude()`.
- **Anotaciones**: Uso de `annotate`.
- **Raw SQL**: Ejecución de `Cliente.objects.raw()`.

**Resultado de la ejecución:**
```text
--- Limpiando datos ---
--- Creando datos (CRUD - Create) ---
--- Leyendo datos (CRUD - Read) ---
Clientes: 2
Cuentas: 3
--- Actualizando datos (CRUD - Update) ---
Luis telefono: 987654321
--- Consultas Avanzadas (Filter, Exclude, Annotate) ---
Clientes empiza con A: ['Ana García']
Cuentas no ahorro: ['1002', '2001']
Cuenta 1001 tiene 2 transacciones
Cuenta 1002 tiene 1 transacciones
Cuenta 2001 tiene 0 transacciones
--- Raw SQL ---
Clientes con telefono (RAW): ['Ana García', 'Luis Pérez']
```

## 4. Vistas CRUD y Templates (Lección 5)
Se implementaron Vistas Basadas en Clases (CBV) para la entidad `Cliente`.
Los templates utilizan **Bootstrap 5**.

## 5. Aplicaciones Preinstaladas (Lección 6)
- **Admin**: Modelos registrados en `/admin`.
- **Auth**: Login en `registration/login.html`.
- **Static**: Configuración estándar.

## 6. Pruebas Automáticas
Se ejecutaron pruebas unitarias (`python manage.py test`) validando Modelos y Vistas.
**Resultado:** `Ran 3 tests in 0.067s OK`

## Conclusión
El proyecto cumple con todos los requerimientos establecidos en la guía del módulo.
