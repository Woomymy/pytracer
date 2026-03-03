from pytracer import LineCommand
from pytracer.util import no_if
from pytracer.enums import LineTransportInput
from pytracer.typing import PasswordString

@LineCommand()
def password(password: PasswordString) -> str:
    return f"password {password}"

@LineCommand()
def line_login(local: bool = False, *, no: bool = False) -> str:
    return no_if(no, "login local" if local else "login")

@LineCommand()
def line_exec(*, no: bool = False) -> str:
    return no_if(no, "exec")

@LineCommand()
def transport_input(input: LineTransportInput | list[LineTransportInput]):
    input_str = str(input) if type(input) != list else ' '.join(str(v) for v in input)
    return f"transport input {input_str}"
