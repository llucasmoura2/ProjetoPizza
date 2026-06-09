from django.db import models
import uuid

# Create your models here.


class Produto(models.Model):

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=20)
    description = models.CharField(max_length=100)
    price = models.FloatField()
    category = models.CharField(max_length=20)
    inventory = models.IntegerField()

    def __str__(self):
        return self.name
