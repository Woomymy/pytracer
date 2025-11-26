from cisconfv2.Enums import ConfigurationMode

class InvalidConfigModeException(Exception):
    """
    Call to function made in an invalid context
    """

    def __init__(self, found_ctx: ConfigurationMode, expected_ctx: list[ConfigurationMode | None]):
        self.__found = found_ctx
        self.__expected = expected_ctx

    def __str__(self) -> str:
        return f"Found: {self.__found}, wanted: {self.__expected}"
