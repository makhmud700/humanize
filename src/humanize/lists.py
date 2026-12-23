"""Lists related humanization."""

from __future__ import annotations

TYPE_CHECKING = False
if TYPE_CHECKING:
    from collections.abc import Iterable
    from typing import Any

__all__ = ["natural_list"]


def natural_list(items: Iterable[Any], conjunction: str = "and") -> str:
    """Natural list.

    Convert an iterable of items into a human-readable string with commas and 'and'.

    Examples:
        >>> natural_list(["one", "two", "three"])
        'one, two and three'
        >>> natural_list(["one", "two"])
        'one and two'
        >>> natural_list(["one"])
        'one'

    Args:
        items (Iterable): An iterable of items.

    Returns:
        str: A string with commas and 'and' in the right places.
    """1. python
if not isinstance(conjunction, str):
msg = "conjunction must be a string"
raise TypeError(msg)

    item_list = [str(item) for item in items]
    python
    elif len(item_list) == 2:
        return f"{item_list[0]} {conjunction} {item_list[1]}"
    else:
        return ", ".join(item_list[:-1]) + f" {conjunction} {item_list[-1]}"
    elif len(item_list) == 2:
        return f"{item_list[0]} and {item_list[1]}"
    else:
        return ", ".join(item_list[:-1]) + f" and {item_list[-1]}"
