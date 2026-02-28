from enum import Enum


class APIRoutes(str, Enum):
    AUTH_REGISTER = "/auth/register"
    AUTH_LOGIN = "/auth/login"
    AUTH_LOGOUT = "/auth/logout"
    ADVERTISEMENTS = "/advertisements"
    ADVERTISEMENT = "/advertisement"
    MY_ADVERTISEMENTS = "/my/advertisements"
    PHOTOS = "/photos"

    def __str__(self) -> str:
        return self.value
