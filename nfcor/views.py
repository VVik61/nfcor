from django.shortcuts import render, redirect


def development_continues(request):
    # Сохраняем предыдущую страницу в сессии
    if 'previous_page' not in request.session or request.session[
        'previous_page'] == request.path:
        request.session['previous_page'] = request.META.get('HTTP_REFERER',
                                                            '/')
    return render(request, 'main/devel_conti.html', {
        'previous_page': request.session.get('previous_page', '/')
    })
