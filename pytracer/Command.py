from typing import Callable
from pydantic import validate_call, ValidationError

from pytracer.enums import ExecutionContext, ConfigurationMode
from pytracer.exceptions import InvalidContextException, InvalidConfigModeException

class Command:
    """
    Cisco ios command definition helper
    """

    @validate_call
    def __init__(self, ctxs: list[ExecutionContext] = [], cfg_modes: list[ConfigurationMode | None] = [None]):
        self.__expected_ctxs = ctxs
        self.__config_modes = cfg_modes

    def __call__(self, gen_func: Callable):
        # TOOD: Fix validation
        validated_func = validate_call(gen_func)

        def wrap(*args, **kwargs):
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

            isno = 'no' in kwargs and kwargs['no'] == True
            try:
                return destcb._conf_add(validated_func(*args, **kwargs))
            except ValidationError as e:
                if isno:
                    shouldignore = True
                    for error in e.errors():
                        if error["type"] not in ['missing', 'missing_argument', 'string_too_short']:
                            shouldignore = False

                    if not shouldignore:
                        raise
                    else:
                        return destcb._conf_add(gen_func(*args, **kwargs))
                else:
                    raise

        return wrap

class InterfaceCommand(Command):
    def __init__(self) -> None:
        super().__init__(
            ctxs=[ExecutionContext.ConfigureTerminal],
            cfg_modes=[ConfigurationMode.Interface]
        )
