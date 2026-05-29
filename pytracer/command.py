"""
Switch command decorator that checks if execution context and configuration modes are respected
"""

from typing import Callable, Optional
from inspect import signature

from pydantic import validate_call

from pytracer import ConfigBuilder
from pytracer.enums import ExecutionContext, ConfigurationMode
from pytracer.exceptions import InvalidContextException, InvalidConfigModeException
from pytracer.typing import OptionalIfNo, validate_nocall, remove_container_type_if
from pytracer.util import deepcopy_function


class Command:
    """
    Cisco ios command definition helper
    """

    @validate_call
    def __init__(self, ctxs: Optional[list[ExecutionContext]] = None,
                 cfg_modes: Optional[list[ConfigurationMode | None]] = None):
        self.__expected_ctxs = ctxs if ctxs is not None else []
        self.__config_modes = cfg_modes if cfg_modes is not None else []

    def __call__(self, gen_func: Callable):
        def wrap(*args, **kwargs):
            annotated_func = deepcopy_function(gen_func)
            config_builder = ConfigBuilder()

            sig = signature(annotated_func).bind(*args, **kwargs)
            sig.apply_defaults()

            is_no = sig.arguments.get('no', False)
            remove_container_type_if(not is_no, annotated_func, OptionalIfNo)

            if len(self.__expected_ctxs) != 0:
                ctx = config_builder.get_current_ctx()

                if ctx not in self.__expected_ctxs:
                    raise InvalidContextException(ctx, self.__expected_ctxs)

                if ctx == ExecutionContext.ConfigureTerminal:
                    config_mode = config_builder.get_config_mode()
                    if config_mode not in self.__config_modes:
                        raise InvalidConfigModeException(
                            config_mode, self.__config_modes)

            validate_nocall(annotated_func, **sig.arguments)
            res = gen_func(*args, **kwargs)

            if isinstance(res, list):
                for line in res:
                    config_builder.conf_add(line)
            else:
                config_builder.conf_add(res)

        return wrap


class UniversalCommand(Command):
    """
    A command that can run everywhere (in all configuration modes and contexes)
    """

    def __init__(self):
        super().__init__(
            ctxs=[ctx for ctx in ExecutionContext],
            cfg_modes=[mode for mode in ConfigurationMode] + [None]
        )


class PrivilegedCommand(Command):
    """
    A command that should be run in privileged mode (enable)
    """

    def __init__(self) -> None:
        super().__init__(
            ctxs=[ExecutionContext.Privileged],
            cfg_modes=[None]
        )


class ConfigureTerminalCommand(Command):
    """
    A command that should be run in the global configuration mode (`configure terminal`)
    """

    def __init__(self, cfg_modes: list[ConfigurationMode | None] = [None]) -> None:
        super().__init__(
            ctxs=[ExecutionContext.ConfigureTerminal],
            cfg_modes=cfg_modes
        )


class InterfaceCommand(ConfigureTerminalCommand):
    """
    Command that should be run in interface configuration mode
    """

    def __init__(self) -> None:
        super().__init__(
            [ConfigurationMode.Interface]
        )


class LineCommand(ConfigureTerminalCommand):
    """
    Command that should be run in line configuration mode
    """

    def __init__(self) -> None:
        super().__init__(
            [ConfigurationMode.Line]
        )
