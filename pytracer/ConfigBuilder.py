from pytracer.enums import ExecutionContext, InterfaceType, ConfigurationMode, LineType
from pydantic import validate_call, Field
from typing import Annotated, Optional, Self
from contextlib import contextmanager

class ConfigBuilder:
    """
    Cisco configuration builder with some checks enabled by default
    """
    _instance: Optional[Self] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.__initialized = False
        return cls._instance
    
    def reset(self):
        self.__current_ctx = ExecutionContext.Privileged
        self.__config_mode = None
        self.__script = []

    def __init__(self):
        if self.__initialized:
            return
        self.__initialized = True
        self.reset()
    
    @classmethod
    def reset_instance(cls):
        if cls._instance is not None:
            cls._instance.reset()

    @validate_call
    def _conf_add(self, line: str, indent_depth: int = -1) -> None:
        if indent_depth == -1:
            if self.__current_ctx == ExecutionContext.ConfigureTerminal:
                if self.__config_mode is not None:
                    indent_depth = 2
                else:
                    indent_depth = 1
            elif self.__current_ctx == ExecutionContext.Privileged:
                indent_depth = 0
        
        self.__script.append("    " * indent_depth + line)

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
            self._conf_add("end", 0)
        else:
            # Go to conf t
            self._conf_add("configure terminal", 0)

        self.__current_ctx = ctx

    def get_config_mode(self) -> ConfigurationMode:
        return self.__config_mode

    # Blocks configuration
    @contextmanager
    @validate_call
    def block(self, line: str):
        self._conf_add(line, 1)

        try:
            yield None
        finally:
            self._conf_add("exit", 1)

    @contextmanager
    @validate_call
    def line(self, linetype: LineType, lineid: int):
        self.__config_mode = ConfigurationMode.Line
        with self.block(f"line {linetype} {lineid}"):
            yield

        self.__config_mode = None

    @contextmanager
    @validate_call
    def lines(self, linetype: LineType, rangestart: int, rangeend: int):
        self.__config_mode = ConfigurationMode.Line
        with self.block(f"line {linetype} {rangestart} {rangeend}"):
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
            line = f"interface {interfacetype} {interfacename}"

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

    def print(self): # pragma: no cover
        print('\n'.join(self.__script))

    def get_script(self) -> list[str]:
        return self.__script
