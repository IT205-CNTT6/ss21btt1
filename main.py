"""
Highlands Coffee Mini POS.
"""

import logging

from pos_logic import (
    DRINK_MENU,
    add_to_order,
    calculate_total,
    ItemNotFoundError,
    InvalidQuantityError
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

current_order = []


def show_menu():
    """Display menu."""

    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")


def view_drinks():
    """Display drink menu."""

    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, item in DRINK_MENU.items():
        print(
            f"[{code}] - "
            f"{item['name']} - "
            f"{item['price']:,} VNĐ"
        )


def add_drink():
    """Handle add drink."""

    print("\n--- THÊM MÓN VÀO GIỎ ---")

    drink_code = input(
        "Nhập mã đồ uống: "
    )

    try:
        quantity = int(
            input("Nhập số lượng: ")
        )

        add_to_order(
            current_order,
            drink_code,
            quantity
        )

        code = drink_code.strip().upper()

        print(
            f"Đã thêm {quantity} x "
            f"{DRINK_MENU[code]['name']} "
            "vào giỏ hàng."
        )

    except ValueError:
        print(
            "Vui lòng nhập số lượng "
            "là một số nguyên!"
        )

        logging.error(
            "ValueError - "
            "Invalid quantity input"
        )

    except ItemNotFoundError as error:
        print(
            "Mã đồ uống không hợp lệ, "
            "vui lòng kiểm tra lại thực đơn!"
        )

        logging.warning(
            "ItemNotFoundError - Code: %s",
            error
        )

    except InvalidQuantityError as error:
        print(
            "Số lượng phải lớn hơn 0!"
        )

        logging.warning(
            "InvalidQuantityError - "
            "Quantity: %s",
            error
        )


def view_order():
    """Display current order."""

    if not current_order:
        print(
            "\nGiỏ hàng trống, "
            "vui lòng chọn món "
            "(Chức năng 2)."
        )
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")

    total = 0

    print(
        "Mã SP | Tên đồ uống"
        " | Đơn giá | SL | Thành tiền"
    )

    for item in current_order:
        code = item["code"]
        quantity = item["quantity"]

        drink = DRINK_MENU[code]

        subtotal = (
            drink["price"] * quantity
        )

        total += subtotal

        print(
            f"{code:5}"
            f"| {drink['name']:20}"
            f"| {drink['price']:,}"
            f"| {quantity}"
            f"| {subtotal:,}"
        )

    print("-" * 50)

    print(
        f"Tổng tiền cần thanh toán:"
        f" {total:,} VNĐ"
    )


def checkout():
    """Handle payment."""

    if not current_order:
        print(
            "Giỏ hàng trống, "
            "vui lòng chọn món "
            "(Chức năng 2)."
        )
        return

    total = calculate_total(
        current_order
    )

    print("\n--- THANH TOÁN ---")

    print(
        f"Tổng tiền cần thanh toán:"
        f" {total:,} VNĐ"
    )

    confirm = input(
        f"Xác nhận thanh toán "
        f"{total:,} VNĐ? (y/n): "
    ).lower()

    if confirm == "y":
        current_order.clear()

        print(
            "Thanh toán thành công."
        )

        logging.info(
            "Checkout successful"
        )

        print(
            "Giỏ hàng đã được "
            "làm trống."
        )

    elif confirm == "n":
        print(
            "Đã hủy thao tác "
            "thanh toán."
        )

    else:
        print(
            "Lựa chọn không hợp lệ."
            " Thanh toán đã bị hủy."
        )


def main():
    """Program entry."""

    while True:
        show_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            view_drinks()

        elif choice == "2":
            add_drink()

        elif choice == "3":
            view_order()

        elif choice == "4":
            checkout()

        elif choice == "5":
            logging.info(
                "Cashier logged out. "
                "System shutdown."
            )

            print(
                "Đã thoát ca làm việc."
                " Hẹn gặp lại!"
            )

            break

        else:
            print(
                "Lựa chọn không hợp lệ."
            )


if __name__ == "__main__":
    main()