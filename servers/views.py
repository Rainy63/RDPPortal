from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from .models import ServerVPN

# Create your views here.
def vpn_list(request):
    result = ServerVPN.objects.all()
    return render(request, 'servers/list.html', {'servers': result})
