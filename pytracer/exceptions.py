"""
Custom exceptions
"""
from pytracer.enums import ConfigurationMode, ExecutionContext

class InvalidConfigException(Exception):
    """
    Invalid configuration operation
    """

    def __init__(self, message: str):
        self.__msg = message

    def __str__(self) -> str:
        return self.__msg

class InvalidConfigModeException(Exception):
    """
    Call to function made in an invalid context
    """

    def __init__(self, found_ctx: ConfigurationMode, expected_ctx: list[ConfigurationMode | None]):
        self.__found = found_ctx
        self.__expected = expected_ctx

    def __str__(self) -> str:
        return f"Found: {self.__found}, wanted: {self.__expected}"

class InvalidContextException(Exception):
    """
    Call to function made in an invalid context
    """

    def __init__(self, found_ctx: ExecutionContext, expected_ctx: list[ExecutionContext]):
        self.__found = found_ctx
        self.__expected = expected_ctx

    def __str__(self) -> str:
        return f"Found: {self.__found}, wanted: {self.__expected}"
