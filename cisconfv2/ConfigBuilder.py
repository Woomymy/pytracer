from Enums import ExecutionContext, InterfaceType, ConfigurationMode
from Command import Command
from pydantic import StringConstraints, validate_call
from typing import Annotated
from contextlib import contextmanager


class ConfigBuilder:
    """
    Cisco configuration builder with some checks enabled by default
    """

    def __init__(self):
        self.__current_ctx = ExecutionContext.Privileged
        self.__config_mode = None
        self.__script = []

    @validate_call
    def _conf_add(self, line: str) -> None:
        self.__script.append(line)

    @validate_call
    def get_current_ctx(self) -> ExecutionContext:
        return self.__current_ctx

    @validate_call
    def switch_to_context(self, ctx: ExecutionContext):
        if self.__current_ctx == ctx:
            return

        # There are only 2 contexts
        if self.__current_ctx == ExecutionContext.Configure_Terminal:
            # Go back to privileged
            self._conf_add("end")
        else:
            # Go to conf t
            self._conf_add("conf t")

        self.__current_ctx = ctx

    def get_config_mode(self) -> ConfigurationMode:
        return self.__config_mode

    @contextmanager
    @validate_call
    def block(self, line: str):
        self._conf_add(line)

        try:
            yield None
        finally:
            self._conf_add("exit")

    @contextmanager
    @validate_call
    def interface(self, interfacename: str, interfacetype: InterfaceType = InterfaceType.Port):
        if interfacetype == InterfaceType.Port:
            # interface G0/0/0
            line = f"interface {interfacename}"
        else:
            # interface vlan 20
            line = f"interface {interfacetype.value} {interfacename}"

        self.__config_mode = ConfigurationMode.Interface

        with self.block(line):
            yield

        self.__config_mode = None

    @Command(ctxs=[ExecutionContext.Configure_Terminal])
    def hostname(self, hostname: Annotated[str, StringConstraints(min_length=1, max_length=63)]):
        self.__script.append(f"hostname {hostname}")

    def print(self):
        print('\n'.join(self.__script))
