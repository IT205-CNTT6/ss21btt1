"""
Business logic for Highlands Mini POS.
"""

import logging

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}


class ItemNotFoundError(Exception):
    """Raised when drink code is not found."""


class InvalidQuantityError(Exception):
    """Raised when quantity <= 0."""


def add_to_order(order, drink_code, quantity):
    """Add drink to current order."""

    drink_code = drink_code.strip().upper()

    if drink_code not in DRINK_MENU:
        raise ItemNotFoundError(drink_code)

    if quantity <= 0:
        raise InvalidQuantityError(quantity)

    order.append(
        {
            "code": drink_code,
            "quantity": quantity
        }
    )

    logging.info(
        "Added %s of %s to order",
        quantity,
        drink_code
    )


def calculate_total(order):
    """Calculate total amount."""

    total = 0

    for item in order:
        code = item["code"]
        quantity = item["quantity"]

        total += (
            DRINK_MENU[code]["price"]
            * quantity
        )

    return total