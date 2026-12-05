
from .user_store import get_public_user


def site_user(request):
    username = request.session.get('site_username')

    user = get_public_user(username)

    # Удаляем устаревшую сессию, если сервер перезапускался
    if username and user is None:
        request.session.pop('site_username', None)

    return {
        'site_user': user
    }
