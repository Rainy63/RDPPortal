from django.contrib import admin
from django.utils.html import format_html
from .models import Rdp



@admin.register(Rdp)
class RdpAdmin(admin.ModelAdmin):
    list_display = ('name', 'server_change', 'rdp_file', 'enabled')
    search_fields = ('name', 'server__name', 'server__ip',)
    list_filter = ('enabled', 'server__name',)

    def server_change(self, obj):
        html = f"""
            <a href="/admin/servers/server/{obj.server.pk}/change/">{obj.server}</a>
        """
        return  format_html(html)
    server_change.short_description = 'Сервер'

    def rdp_file(self, obj):
        return f"""{obj.server.ip}:{obj.port}"""

    rdp_file.short_description = 'Адрес'



