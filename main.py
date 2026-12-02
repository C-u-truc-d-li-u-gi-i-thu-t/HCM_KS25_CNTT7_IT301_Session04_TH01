"""CLI thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """In lịch sử hóa đơn, tổng điểm và hạng thành viên."""
    if not bills:
        print("Chưa có hóa đơn nào.")
        return
    for index, bill in enumerate(bills, start=1):
        print(f"{index}. {money(bill)}")
    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def add_menu(bills):
    """Nhận và thêm một hóa đơn; báo lỗi dữ liệu không hợp lệ."""
    amount_text = input("Số tiền hóa đơn (đồng): ")
    try:
        amount = add_bill(bills, amount_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {total_points(bills)}.")


def count_menu(bills):
    """Nhận ngưỡng dương và đếm hóa đơn từ ngưỡng trở lên."""
    threshold_text = input("Ngưỡng (đồng): ")
    try:
        threshold = int(threshold_text)
        if threshold <= 0:
            raise ValueError
    except (ValueError, TypeError):
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    count = count_big(bills, threshold)
    print(f"Có {count} hóa đơn từ {money(threshold)} trở lên.")


def largest_menu(bills):
    """In hóa đơn lớn nhất hoặc thông báo khi lịch sử rỗng."""
    amount = largest(bills)
    if amount is None:
        print("Chưa có hóa đơn nào.")
    else:
        print(f"Hóa đơn lớn nhất: {money(amount)}")


def main():
    """Lặp menu đến khi người dùng chọn thoát."""
    bills = make_bills()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_history(bills)
        elif choice == "2":
            add_menu(bills)
        elif choice == "3":
            count_menu(bills)
        elif choice == "4":
            largest_menu(bills)
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
