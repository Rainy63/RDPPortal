from django.contrib import admin
from .models import Server


@admin.register(Server)
class ServerAdmin(admin.ModelAdmin):
    list_display = ('name', 'url',)
    search_fields = ('name',)

    def url(self, obj):
        return f"{obj.ip}:{obj.port}"
    url.short_description = 'Адрес'