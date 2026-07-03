"""Tests for inventory API."""

from app import ItemCreate


def test_item_create():
    payload = ItemCreate(name="Widget", quantity=10)
    assert payload.name == "Widget"
    assert payload.quantity == 10
