# Color dictionary for theme customization
_COLOR_DICT = {}

def set(hex):
    return f"\033[38;2;{int(hex[1:3], 16)};{int(hex[3:5], 16)};{int(hex[5:], 16)}m"

def reset():
    return "\033[0m"

def _get_color_dict():
    """Get the internal color dictionary."""
    return _COLOR_DICT

def _update_color_dict(updates):
    """Update the color dictionary with new values."""
    global _COLOR_DICT
    if isinstance(updates, dict):
        _COLOR_DICT.update(updates)

