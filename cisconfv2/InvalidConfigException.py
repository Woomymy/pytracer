class InvalidConfigException(Exception):
    """
    Invalid configuration operation
    """

    def __init__(self, message: str):
        self.__msg = message

    def __str__(self) -> str:
        return self.__msg
