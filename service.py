"""Inventory service layer."""

from app import _items


def list_items() -> list[dict]:
    return list(_items.values())


def total_quantity() -> int:
    return sum(item["quantity"] for item in _items.values())
