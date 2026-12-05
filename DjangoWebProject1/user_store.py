
from django.contrib.auth.hashers import check_password, make_password


# Хранилище пользователей в памяти
_USERS = {}


def username_exists(username):
    return username.strip().casefold() in _USERS


def email_exists(email):
    normalized_email = email.strip().casefold()

    return any(
        user['email'].casefold() == normalized_email
        for user in _USERS.values()
    )


def create_user(username, email, password):
    normalized_username = username.strip()

    key = normalized_username.casefold()

    _USERS[key] = {
        'username': normalized_username,
        'email': email.strip().lower(),
        'password_hash': make_password(password),
    }


def authenticate_user(identifier, password):
    identifier = identifier.strip().casefold()

    user = _USERS.get(identifier)

    if user is None:
        user = next(
            (
                item for item in _USERS.values()
                if item['email'].casefold() == identifier
            ),
            None
        )

    if user is None:
        return None

    if not check_password(password, user['password_hash']):
        return None

    return {
        'username': user['username'],
        'email': user['email'],
    }


def get_public_user(username):
    if not username:
        return None

    user = _USERS.get(username.strip().casefold())

    if user is None:
        return None

    return {
        'username': user['username'],
        'email': user['email'],
    }
