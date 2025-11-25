from typing import Callable
from Enums import ExecutionContext, ConfigurationMode
from pydantic import validate_call
from InvalidContextException import InvalidContextException
from InvalidConfigModeException import InvalidConfigModeException

class Command:
    """
    Cisco ios command definition helper
    """

    @validate_call
    def __init__(self, ctxs: list[ExecutionContext] = [], cfg_modes: list[ConfigurationMode | None] = [None]):
        self.__expected_ctxs = ctxs
        self.__config_modes = cfg_modes

    def __call__(self, gen_func: Callable):
        validated_func = validate_call(gen_func)

        def wrap(*args, **kwargs):
            if len(self.__expected_ctxs) != 0:
                destcb = args[0]
                ctx = destcb.get_current_ctx()

                if ctx not in self.__expected_ctxs:
                    raise InvalidContextException(ctx, self.__expected_ctxs)
                
                if ctx == ExecutionContext.Configure_Terminal:
                    config_mode = destcb.get_config_mode()
                    if config_mode not in self.__config_modes:
                        raise InvalidConfigModeException(config_mode, self.__config_modes)

            return validated_func(*args, **kwargs)

        return wrap
