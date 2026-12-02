from exceptions.standard import StandardException

class OrderNotFoundException(StandardException):
    def __init__(self):
        super().__init__(
            message="pedido não encontrado",
            status_code=404,
            error="Conflict"
        )