class StandardException(Exception):
    def __init__(
        self,
        message: str,
        status_code: int,
        error: str
    ):
        self.message = message
        self.status_code = status_code
        self.error = error

        super().__init__(message)