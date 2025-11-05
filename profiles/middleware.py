from django.shortcuts import redirect


def require_login(get_response):
    def middleware(request):
        if request.user.is_authenticated \
                or request.path == '/auth/login/' \
                or request.path == '/admin/login/' \
                or request.path == '/admin/' \
                or request.path == '/admin'\
                or '/api/' in request.path:
            response = get_response(request)
            return response

        return redirect('/auth/login/')

    return middleware
