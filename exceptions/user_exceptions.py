from exceptions.standard import StandardException


class InvalidCredentialsException(StandardException):
    def __init__(self):
        super().__init__(
            message="E-mail ou senha incorretos",
            status_code=401,
            error="Unauthorized"
        )

class EmailAlreadyRegisteredException(StandardException):
    def __init__(self):
        super().__init__(
            message="E-mail já cadastrado",
            status_code=409,
            error="Conflict"
        )

class ResourceNotFoundException(StandardException):
    def __init__(self):
        super().__init__(
            message="E-mail já cadastrado",
            status_code=404,
            error="Conflict"
        )