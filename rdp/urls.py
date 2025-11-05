from django.urls import path
from rdp.views import rdp_list, rdp_file


urlpatterns = [
    path('list/', rdp_list, name='rdp_list'),
    path('file/<int:rdp_id>/', rdp_file)
]
