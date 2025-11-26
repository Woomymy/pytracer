from cisconfv2.Enums import ExecutionContext

class InvalidContextException(Exception):
    """
    Call to function made in an invalid context
    """

    def __init__(self, found_ctx: ExecutionContext, expected_ctx: list[ExecutionContext]):
        self.__found = found_ctx
        self.__expected = expected_ctx

    def __str__(self) -> str:
        return f"Found: {self.__found}, wanted: {self.__expected}"
