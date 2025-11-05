from django.db import models
from servers.models import Server


class Rdp(models.Model):
    name = models.CharField(max_length=100, verbose_name='Имя')
    server = models.ForeignKey(Server, on_delete=models.CASCADE, verbose_name='Сервер')
    port = models.IntegerField(verbose_name='port')
    description = models.TextField(verbose_name="Описание", blank=True)
    enabled = models.BooleanField(verbose_name='Состояние', default=True)

    class Meta:
        verbose_name = "Рабочий стол"
        verbose_name_plural = "Рабочие столы"

    def __str__(self):
        return self.name