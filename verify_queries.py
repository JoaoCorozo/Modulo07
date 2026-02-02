import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'websolutions_platform.settings')
django.setup()

from gestion.models import Cliente, Cuenta, Transaccion
from django.db.models import Count, Sum

def run():
    print("--- Limpiando datos ---")
    Cliente.objects.all().delete()

    print("--- Creando datos (CRUD - Create) ---")
    c1 = Cliente.objects.create(nombre="Ana García", email="ana@example.com", telefono="123456789")
    c2 = Cliente.objects.create(nombre="Luis Pérez", email="luis@example.com")
    
    cuenta1 = Cuenta.objects.create(numero="1001", saldo=5000, cliente=c1, tipo='ahorro')
    cuenta2 = Cuenta.objects.create(numero="1002", saldo=1500, cliente=c1, tipo='corriente')
    cuenta3 = Cuenta.objects.create(numero="2001", saldo=10000, cliente=c2, tipo='corriente')

    Transaccion.objects.create(cuenta=cuenta1, monto=100, tipo='deposito')
    Transaccion.objects.create(cuenta=cuenta1, monto=50, tipo='retiro')
    Transaccion.objects.create(cuenta=cuenta2, monto=200, tipo='transferencia')

    print("--- Leyendo datos (CRUD - Read) ---")
    print(f"Clientes: {Cliente.objects.count()}")
    print(f"Cuentas: {Cuenta.objects.count()}")

    print("--- Actualizando datos (CRUD - Update) ---")
    c2.telefono = "987654321"
    c2.save()
    print(f"Luis telefono: {Cliente.objects.get(email='luis@example.com').telefono}")

    print("--- Consultas Avanzadas (Filter, Exclude, Annotate) ---")
    # Filtro
    clientes_con_a = Cliente.objects.filter(nombre__istartswith='A')
    print(f"Clientes empiza con A: {[c.nombre for c in clientes_con_a]}")

    # Exclude
    cuentas_no_ahorro = Cuenta.objects.exclude(tipo='ahorro')
    print(f"Cuentas no ahorro: {[c.numero for c in cuentas_no_ahorro]}")

    # Annotate
    cuentas_con_transacciones = Cuenta.objects.annotate(num_trans=Count('transacciones'))
    for c in cuentas_con_transacciones:
        print(f"Cuenta {c.numero} tiene {c.num_trans} transacciones")

    print("--- Raw SQL ---")
    # Nota: Usamos la tabla gestion_cliente creada por Django
    raw_query = "SELECT * FROM gestion_cliente WHERE telefono IS NOT NULL"
    clientes_con_tel = Cliente.objects.raw(raw_query)
    print(f"Clientes con telefono (RAW): {[c.nombre for c in clientes_con_tel]}")

if __name__ == "__main__":
    run()
