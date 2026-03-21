from django.contrib.auth.models import User
from django.db import models
from rdp.models import Rdp


class Profile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    login = models.CharField('Имя пользователя', max_length=100, blank=True)
    password = models.CharField('Пароль', max_length=100, blank=True)
    telegram = models.CharField(verbose_name='Телеграм', max_length=50, blank=True, help_text='Тег телеграм без @')
    rdp = models.ManyToManyField(Rdp, verbose_name="Рабочие столы", blank=True,)

    class Meta:
        verbose_name = "Профиль"
        verbose_name_plural = 'Профили'

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"