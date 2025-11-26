def no_if(no: bool, command: str, optparams: str = "") -> str:
    """
    Returns "no <command>" if the "no" input is true. Otherwise, returns
    command + optparams
    """

    if no:
        return f"no {command}"
    else:
        return f"{command} {optparams}"
