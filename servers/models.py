from django.db import models


class Server(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя сервера")
    ip = models.GenericIPAddressField(verbose_name='ip')
    port = models.IntegerField(verbose_name='port')
    description = models.TextField(verbose_name='Описание', blank=True)

    class Meta:
        verbose_name = 'Сервер'
        verbose_name_plural = 'Серверы'

    def __str__(self):
        return self.name