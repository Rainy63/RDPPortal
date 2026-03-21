from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from profiles.models import Profile
from rdp.models import Rdp
from .forms import SearchForm



# Create your views here.
def rdp_list(request):
    profile = get_object_or_404(Profile, user=request.user)
    form = SearchForm()
    q = ''
    if 'q' in request.GET:
        form = SearchForm(request.GET)
        if form.is_valid():
            cd = form.cleaned_data
            q = cd.get('q')
            results = (Rdp.objects.filter(profile=profile, enabled=True, name__icontains=cd.get('q')) |
                       Rdp.objects.filter(profile=profile, enabled=True, server__ip__icontains=cd.get('q')))
    else:
        results = Rdp.objects.filter(profile=profile, enabled=True)

    return render(request, 'rdp/list.html', {'rdp': results, 'form': form, 'q': q})


def translit_russian(text):
    """
    Простая функция для транслитерации русского текста.
    """
    cyrillic_to_latin = {
        'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd', 'е': 'e', 'ё': 'yo',
        'ж': 'zh', 'з': 'z', 'и': 'i', 'й': 'y', 'к': 'k', 'л': 'l', 'м': 'm',
        'н': 'n', 'о': 'o', 'п': 'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u',
        'ф': 'f', 'х': 'kh', 'ц': 'ts', 'ч': 'ch', 'ш': 'sh', 'щ': 'sch',
        'ъ': '', 'ы': 'y', 'ь': '', 'э': 'e', 'ю': 'yu', 'я': 'ya',
        'А': 'A', 'Б': 'B', 'В': 'V', 'Г': 'G', 'Д': 'D', 'Е': 'E', 'Ё': 'Yo',
        'Ж': 'Zh', 'З': 'Z', 'И': 'I', 'Й': 'Y', 'К': 'K', 'Л': 'L', 'М': 'M',
        'Н': 'N', 'О': 'O', 'П': 'P', 'Р': 'R', 'С': 'S', 'Т': 'T', 'У': 'U',
        'Ф': 'F', 'Х': 'Kh', 'Ц': 'Ts', 'Ч': 'Ch', 'Ш': 'Sh', 'Щ': 'Sch',
        'Ъ': '', 'Ы': 'Y', 'Ь': '', 'Э': 'E', 'Ю': 'Yu', 'Я': 'Ya', ' ': '_'
    }
    return ''.join(cyrillic_to_latin.get(char, char) for char in text)

def rdp_file(request, rdp_id):
    rdp = get_object_or_404(Rdp, id=rdp_id)
    profile = get_object_or_404(Profile, user=request.user)

    rdp_content = f"""winposstr:s:0,1,0,0,1920,1080
session bpp:i:32
full address:s:{rdp.server.ip}:{rdp.port}
compression:i:1
keyboardhook:i:1
audiomode:i:0
audioqualitymode:i:0
drivestoredirect:s:
redirectprinters:i:0
redirectcomports:i:0
redirectsmartcards:i:0
redirectclipboard:i:1
redirectposdevices:i:0
displayconnectionbar:i:1
autoreconnection enabled:i:1
networkautodetect:i:1
authentication level:i:0
enablecredsspsupport:i:1
prompt for credentials:i:0
negotiate security layer:i:1
username:s:{profile.login}
domain:s:
remoteapplicationmode:i:0
alternate shell:s:
shell working directory:s:
disable cursor setting:i:0
connect to console:i:0
administrative session:i:0
disable wallpaper:i:0
disable full window drag:i:0
allow desktop composition:i:0
allow font smoothing:i:0
disable menu anims:i:0
disable themes:i:0
bitmapcachepersistenable:i:1
BBarPinned:i:1
gatewaycredentialssource:i:4
gatewayhostname:s:
gatewayprofileusagemethod:i:0
gatewayusagemethod:i:2
gatewaybrokeringtype:i:0
promptcredentialonce:i:0
smart sizing:i:0
videoplaybackmode:i:0
audiocapturemode:i:0
bandwidthautodetect:i:1
AutoReconnectEnabled:i:1
MaxReconnectAttempts:i:5
redirectlocation:i:0
enablerdsaadauth:i:0
redirectwebauthn:i:0
"""

    name = translit_russian(rdp.name)

    response = HttpResponse(rdp_content, content_type='application/octet-stream; charset=utf-8')
    response['Content-Disposition'] = f'attachment; filename="{name}.rdp"'
    return response
