from django.contrib import admin
from .models import Server, ServerVPN


@admin.register(Server)
class ServerAdmin(admin.ModelAdmin):
    list_display = ('name', 'url',)
    search_fields = ('name',)

    def url(self, obj):
        return f"{obj.ip}:{obj.port}"
    url.short_description = 'Адрес'


@admin.register(ServerVPN)
class ServerVPNAdmin(admin.ModelAdmin):
    list_display = ('name', 'ip', 'port', 'type')
    search_fields = ('name', 'ip')
    list_filter = ('type',)