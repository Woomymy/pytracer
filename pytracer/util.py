from typing import Callable, get_args, get_origin
from copy import copy
from pytracer.typing import OptionalIfNo
from pydantic import TypeAdapter

def no_if(no: bool, command: str, optparams: str = "") -> str:
    """
    Returns "no <command>" if the "no" input is true. Otherwise, returns
    command + optparams
    """

    if no:
        return f"no {command}"
    else:
        return f"{command} {optparams}"

def format_optionals_in_order(options: list, command: str = "") -> str:
    """
    Formats paramaters and expects options[n-1] to be set
    Example:
    [100, "tag", None]: "100 tag"
    [None, "tag", true]: Error because the first one had to be set
    """

    noneposition = -1
    for idx, option in enumerate(options):
        if option is None:
            noneposition = idx
            break
    
    if noneposition != -1:
        # Check if theres no option set after `None`
        for i in range(noneposition, len(options)):
            if options[i] is not None:
                raise ValueError(f"Invalid options set for command {command}: {options}")

    found_options = options if noneposition == -1 else options[:noneposition]

    return ' '.join(str(o) for o in found_options)

def validate_nocall(func: Callable, **kwargs):
    """
    Calls pydantic validation but doesn't call the function
    """
    for k, v in kwargs.items():
        if k in func.__annotations__:
            TypeAdapter(func.__annotations__[k]).validate_python(v)

def validate_extra_if(cond: bool, func: Callable, remove_type: type = OptionalIfNo, **kwargs):
    """
    Validates extra alguments marked by <remove_type> only if <cond> is met
    remove should be an alias of Option[T] or Union[T] where T is the type
    """
    if cond:
        func_clone = copy(func)
        annotations = func_clone.__annotations__
        # Remove the "remove_type" container to make pydantic ignore None
        for var, annotation in annotations.items():
            if get_origin(annotation) is remove_type:
                # OptionalIfNo[str] -> str
                annotations[var] = get_args(annotation)[0]

        # Use pydantic to validate the function
        validate_nocall(func_clone, **kwargs)
