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
