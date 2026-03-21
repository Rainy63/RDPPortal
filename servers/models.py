from random import choices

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


class ServerVPN(models.Model):
    TYPE = [
        ('1', 'VPN'),
        ('2', 'Proxy')
    ]
    name = models.CharField('Имя', max_length=100)
    type = models.CharField('Тип', choices=TYPE, max_length=1)
    ip = models.GenericIPAddressField(verbose_name='ip')
    port = models.IntegerField(verbose_name='port')
    login = models.CharField('Логин', max_length=100, blank=True)
    password = models.CharField('Пароль', max_length=100, blank=True)

    class Meta:
        verbose_name = 'VPN/Proxy'

    def __str__(self):
        return self.type +'-'+ self.name
