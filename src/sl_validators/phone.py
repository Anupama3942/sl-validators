import re

def validate_phone(value: str) -> bool:
    """Check the basic shape of a Sri Lankan mobile number."""
    if not isinstance(value, str):
        return False
    
    # Accepts 07XXXXXXXX, 947XXXXXXXX, and +947XXXXXXXX.
    return re.fullmatch(r"(?:0|\+94|94)7[0-9]{8}", value) is not None

def parse_phone(value: str) -> dict:
    """Validate and format a Sri Lankan mobile number."""
    if not isinstance(value, str):
        return {"valid": False, "formatted": None}
    
    for index, character in enumerate(value):
        if character in " -":
            if (
                index == 0
                or index == len(value) - 1
                or not value[index - 1].isdigit()
                or not value[index + 1].isdigit()
            ):
                return {"valid": False, "formatted": None}

    cleaned = value.replace(" ", "").replace("-", "")

    if not validate_phone(cleaned):
        return {"valid": False, "formatted": None}

    if cleaned.startswith("+94"):
        local = "0" + cleaned[3:]
    elif cleaned.startswith("94"):
        local = "0" + cleaned[2:]
    else:
        local = cleaned

    formatted = f"+94 {local[1:3]} {local[3:6]} {local[6:10]}"

    return {"valid": True, "formatted": formatted}