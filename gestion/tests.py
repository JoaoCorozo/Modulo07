from django.test import TestCase, Client
from django.urls import reverse
from .models import Cliente, Cuenta

class ClienteModelTest(TestCase):
    def setUp(self):
        self.cliente = Cliente.objects.create(
            nombre="Juan Prueba",
            email="juan@test.com",
            telefono="11223344"
        )

    def test_cliente_creation(self):
        """Valida que el cliente se crea correctamente"""
        self.assertEqual(self.cliente.nombre, "Juan Prueba")
        self.assertEqual(str(self.cliente), "Juan Prueba")

class CuentaModelTest(TestCase):
    def setUp(self):
        self.cliente = Cliente.objects.create(nombre="Ana", email="ana@test.com")
        self.cuenta = Cuenta.objects.create(
            numero="CUENTA-001",
            saldo=1000,
            cliente=self.cliente,
            tipo='ahorro'
        )

    def test_cuenta_creation(self):
        """Valida creación y relación de cuenta"""
        self.assertEqual(self.cuenta.saldo, 1000)
        self.assertEqual(self.cuenta.cliente.nombre, "Ana")

class ClienteViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.cliente = Cliente.objects.create(nombre="Test View", email="view@test.com")

    def test_cliente_list_view(self):
        """Valida que la vista de lista carga correctamente"""
        response = self.client.get(reverse('cliente_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test View")
        self.assertTemplateUsed(response, 'gestion/cliente_list.html')
