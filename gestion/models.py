from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.nombre

class Cuenta(models.Model):
    TIPO_CUENTA_CHOICES = [
        ('ahorro', 'Ahorro'),
        ('corriente', 'Corriente'),
    ]
    numero = models.CharField(max_length=20, unique=True)
    saldo = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='cuentas')
    tipo = models.CharField(max_length=50, choices=TIPO_CUENTA_CHOICES, default='corriente')

    def __str__(self):
        return f"{self.tipo} - {self.numero}"

class Transaccion(models.Model):
    TIPO_CHOICES = [
        ('deposito', 'Depósito'),
        ('retiro', 'Retiro'),
        ('transferencia', 'Transferencia'),
    ]
    cuenta = models.ForeignKey(Cuenta, on_delete=models.CASCADE, related_name='transacciones')
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tipo} - {self.monto} ({self.fecha})"
