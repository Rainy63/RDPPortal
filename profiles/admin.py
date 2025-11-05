from django.contrib import admin
from django.utils.html import format_html

from .models import Profile

# Register your models here.
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'telegram_url')
    filter_horizontal = ("rdp",)

    def telegram_url(self, obj):
        html = f"""
            <a href="https://t.me/{obj.telegram}">
                @{obj.telegram}
            </a>
        """
        return format_html(html)
    telegram_url.short_description = 'Телеграм'