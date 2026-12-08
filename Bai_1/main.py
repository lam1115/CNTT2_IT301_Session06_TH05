"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""

import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def show_transactions(txs, k):
    """In k giao dịch mới nhất, giao dịch mới nhất nằm trên cùng."""
    for tx in latest_first(txs, k):
        print(f"{tx[0]} | {tx[1]} | {money(tx[2])}")


def view_statement(txs):
    """Nhập số lượng và hiển thị sao kê."""
    try:
        k = int(input("Số giao dịch: ").strip())

        if k < 1:
            raise ValueError
    except ValueError:
        print("Lỗi: Số giao dịch phải là số nguyên dương")
        return

    show_transactions(txs, k)


def create_transaction(txs):
    """Nhập nội dung, số tiền và ghi giao dịch mới."""
    content = input("Nội dung: ")
    amount_text = input("Số tiền (âm là tiền ra): ")

    try:
        tx = add_tx(txs, content, amount_text)
        print(f"Đã ghi {tx[0]}: {money(tx[2])}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def view_capacity():
    """Nhập n và in các mốc thay đổi dung lượng list."""
    try:
        n = int(input("Số phần tử (1-100): ").strip())
        if n < 1 or n > 100:
            raise ValueError
    except ValueError:
        print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
        return

    print("số phần tử | getsizeof (byte)")
    for count, size in capacity_steps(n):
        print(f"{count} | {size}")


def compare_performance():
    """Đo và in thời gian của hai cách tạo sao kê."""
    rows = benchmark((20000, 40000, 80000), number=1)

    print("n | insert(0) (ms) | đọc từ cuối (ms)")
    for n, old_ms, new_ms in rows:
        print(f"{n} | {old_ms:.2f} | {new_ms:.2f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_statement(txs)
        elif choice == "2":
            create_transaction(txs)
        elif choice == "3":
            view_capacity()
        elif choice == "4":
            compare_performance()
        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng MB Bank!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print("\n[menu chính]")


if __name__ == "__main__":
    main()
