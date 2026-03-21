from django.contrib import admin
from django.utils.safestring import mark_safe

from .models import *


class FileInline(admin.StackedInline):
    model = File
    extra = 0


class ConnectionInline(admin.StackedInline):
    model = Connection
    extra = 0
    fieldsets = [
        (None, {
            'fields': ('name', 'type', 'port',)
        }),
        ('Учетные данные', {
            'classes': ('collapse',),
            'fields': ('login', 'password',)
        }),
    ]

# Register your models here.
@admin.register(Server)
class ServerAdmin(admin.ModelAdmin):

    list_display = ('name', 'ip', 'port')
    search_fields = ('name', 'ip',)
    readonly_fields = ('lk_url',)
    fieldsets = [
        (None, {
            'fields': ('name', 'ip', 'port', 'login_ssh', 'password_ssh', 'description',)
        }),
        ('Учетная запись', {
            'classes': ('collapse',),
            'fields': ('provider', 'lk_url', 'login', 'password',)
        })
    ]
    inlines = [ConnectionInline]

    def lk_url(self, obj):
        if not obj.provider.url:
            return ""
        return mark_safe(u'<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (obj.provider.url, obj.provider.url))
    lk_url.short_description = 'Кабинет'
    lk_url.allow_tags = True


@admin.register(Type)
class TypeAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(Provider)
class ProviderAdmin(admin.ModelAdmin):
    list_display = ('name', 'url')