# models.py
from django.db import models

class Pedido(models.Model):
    ESTADO_CHOICES = [
        ('Pendiente', 'Pendiente'),
        ('Procesando', 'Procesando'),
        ('Enviado', 'Enviado'),
        ('Entregado', 'Entregado'),
        ('Cancelado', 'Cancelado'),
    ]
    METODO_PAGO_CHOICES = [
        ('Tarjeta', 'Tarjeta de Crédito/Débito'),
        ('PayPal', 'PayPal'),
        ('Transferencia', 'Transferencia Bancaria'),
        ('Efectivo', 'Efectivo contra entrega'),
    ]

    # Campo 'usuario' como CharField, según tu necesidad
    usuario = models.CharField(max_length=100)
    fecha_pedido = models.DateField(auto_now_add=True)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='Pendiente')
    total = models.DecimalField(max_digits=10, decimal_places=2)
    metodo_pago = models.CharField(max_length=50, choices=METODO_PAGO_CHOICES, default='Tarjeta')

    def __str__(self):
        return f'Pedido #{self.id} de {self.usuario} - {self.estado}'

    class Meta:
        ordering = ['-fecha_pedido'] # Opcional: Ordena los pedidos por fecha más reciente