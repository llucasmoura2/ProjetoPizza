from django.db import models
import uuid


class Pedido(models.Model):

    STATUS_CHOICES = [
        ('aberto', 'Aberto'),
        ('preparando', 'Preparando'),
        ('pronto', 'Pronto'),
        ('entregue', 'Entregue'),
        ('cancelado', 'Cancelado'),
    ]

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    mesa = models.ForeignKey(
        'Mesas.Mesa',
        on_delete=models.PROTECT
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='aberto'
    )

    data_pedido = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Pedido {self.id}"


class ItemPedido(models.Model):

    pedido = models.ForeignKey(
        Pedido,
        on_delete=models.CASCADE,
        related_name='itens'
    )

    produto = models.ForeignKey(
        'Produtos.Produto',
        on_delete=models.PROTECT
    )

    quantidade = models.PositiveIntegerField(
        default=1
    )

    def __str__(self):
        return f"{self.quantidade}x {self.produto.name}"