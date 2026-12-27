import re

def validate_phone(value: str) -> bool:
    """Check the basic shape of a Sri Lankan mobile number."""
    if not isinstance(value, str):
        return False
    
    # Accepts 07XXXXXXXX, 947XXXXXXXX, and +947XXXXXXXX.
    return re.fullmatch(r"(?:0|\+94|94)7[0-9]{8}", value) is not None