from typing import Callable
from pydantic import validate_call
from inspect import signature

from pytracer.enums import ExecutionContext, ConfigurationMode
from pytracer.exceptions import InvalidContextException, InvalidConfigModeException
from pytracer.typing import OptionalIfNo, validate_nocall, remove_container_type_if
from pytracer.util import deepcopy_function

class Command:
    """
    Cisco ios command definition helper
    """

    @validate_call
    def __init__(self, ctxs: list[ExecutionContext] = [], cfg_modes: list[ConfigurationMode | None] = [None]):
        self.__expected_ctxs = ctxs
        self.__config_modes = cfg_modes

    def __call__(self, gen_func: Callable):
        def wrap(*args, **kwargs):
            annotated_func = deepcopy_function(gen_func)

            sig = signature(annotated_func).bind(*args, **kwargs)
            sig.apply_defaults()

            is_no = sig.arguments.get('no', False)
            remove_container_type_if(not is_no, annotated_func, OptionalIfNo)
            
            destcb = args[0]

            if len(self.__expected_ctxs) != 0:
                ctx = destcb.get_current_ctx()

                if ctx not in self.__expected_ctxs:
                    raise InvalidContextException(ctx, self.__expected_ctxs)

                if ctx == ExecutionContext.ConfigureTerminal:
                    config_mode = destcb.get_config_mode()
                    if config_mode not in self.__config_modes:
                        raise InvalidConfigModeException(
                            config_mode, self.__config_modes)

            validate_nocall(annotated_func, **sig.arguments)
            return destcb._conf_add(
                gen_func(*args, **kwargs))

        return wrap

class InterfaceCommand(Command):
    def __init__(self) -> None:
        super().__init__(
            ctxs=[ExecutionContext.ConfigureTerminal],
            cfg_modes=[ConfigurationMode.Interface]
        )
