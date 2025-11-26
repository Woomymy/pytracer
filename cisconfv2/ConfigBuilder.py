from cisconfv2.Enums import ExecutionContext, InterfaceType, ConfigurationMode, LineType
from pydantic import validate_call, Field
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
        if self.__current_ctx == ExecutionContext.ConfigureTerminal:
            # Go back to privileged
            self._conf_add("end")
        else:
            # Go to conf t
            self._conf_add("conf t")

        self.__current_ctx = ctx

    def get_config_mode(self) -> ConfigurationMode:
        return self.__config_mode

    # Blocks configuration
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
    def line(self, linetype: LineType, lineid: int):
        self.__config_mode = ConfigurationMode.Line
        with self.block(f"line {linetype.value} {lineid}"):
            yield

        self.__config_mode = None

    @contextmanager
    @validate_call
    def lines(self, linetype: LineType, rangestart: int, rangeend: int):
        self.__config_mode = ConfigurationMode.Line
        with self.block(f"line {linetype.value} {rangestart} {rangeend}"):
            yield

        self.__config_mode = None

    @contextmanager
    @validate_call
    def vlan(self, vlanid: Annotated[int, Field(gt=0, le=4094)]):
        self.__config_mode = ConfigurationMode.Vlan
        with self.block(f"vlan {vlanid}"):
            yield

        self.__config_mode = None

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

    @contextmanager
    @validate_call
    def interfaces(self, rangestring: str):
        self.__config_mode = ConfigurationMode.Interface
        with self.block(f"interfaces range {rangestring}"):
            yield
        
        self.__config_mode = None

    def print(self):
        print('\n'.join(self.__script))
