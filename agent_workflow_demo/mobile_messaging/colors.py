"""Named colour constants and a hex colour validator for mobile messaging."""

import re
from typing import Dict

__all__ = [
    "STATUS_COLORS",
    "DEFAULT_STATUS_COLOR",
    "OWN_MESSAGE_COLOR",
    "OTHER_MESSAGE_COLOR",
    "is_valid_hex_color",
]

STATUS_COLORS: Dict[str, str] = {
    "sent": "#9E9E9E",
    "delivered": "#2196F3",
    "read": "#4CAF50",
}
DEFAULT_STATUS_COLOR = "#000000"
OWN_MESSAGE_COLOR = "#DCF8C6"
OTHER_MESSAGE_COLOR = "#FFFFFF"

_HEX_COLOR_RE = re.compile(r"#[0-9A-Fa-f]{6}")


def is_valid_hex_color(value: object) -> bool:
    """
    Check whether a value is a valid #RRGGBB hex colour string.

    Args:
        value (object): The value to check

    Returns:
        bool: True only for strings of the form #RRGGBB (any hex case)
    """
    return (
        isinstance(value, str)
        and _HEX_COLOR_RE.fullmatch(value) is not None
    )
