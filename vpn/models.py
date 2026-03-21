from django.db import models


class Provider(models.Model):
    name = models.CharField('Название', max_length=100, blank=True)
    url = models.URLField()

    class Meta:
        verbose_name = 'Провайдер'
        verbose_name_plural = 'Провайдеры'

    def __str__(self):
        return self.name


class Server(models.Model):
    name = models.CharField("Название", max_length=100, blank=True)
    ip = models.GenericIPAddressField(verbose_name='ip')
    port = models.IntegerField(default=22)
    login_ssh = models.CharField('Логин SSH', max_length=100)
    password_ssh = models.CharField('Пароль SSH', max_length=100)
    description = models.TextField(blank=True)
    provider = models.ForeignKey(Provider, on_delete=models.CASCADE, default=None, null=True)
    login = models.CharField('Логин', max_length=100)
    password = models.CharField('Пароль', max_length=100)

    class Meta:
        verbose_name = "Сервер"
        verbose_name_plural = "Серверы"

    def __str__(self):
        return self.name


class Type(models.Model):
    name = models.CharField("Название", max_length=100, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name = "Тип"
        verbose_name_plural = "Типы"

    def __str__(self):
        return self.name


class Connection(models.Model):
    name = models.CharField('Название', max_length=100)
    server = models.ForeignKey(Server, on_delete=models.CASCADE)
    type = models.ForeignKey(Type, on_delete=models.CASCADE)
    port = models.IntegerField('port', blank=True, null=True, help_text='Если есть')
    login = models.CharField(max_length=100, blank=True)
    password = models.CharField(max_length=100, blank=True)


class File(models.Model):
    def file_url(instance, filename):
        return "vpn/{0}/{1}".format(instance.Connection.id, filename)
    name = models.CharField('Нaзвание', max_length=100, blank=True)
    Connection = models.ForeignKey(Connection, on_delete=models.CASCADE)
    file = models.FileField(upload_to=file_url)

    class Meta:
        verbose_name = 'Файл'
        verbose_name_plural = 'Файлы'

    def __str__(self):
        return self.file.name