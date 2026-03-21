from django.urls import path
from .views import vpn_list


urlpatterns = [
    path('vpn/', vpn_list, name='vpn_list'),
]
