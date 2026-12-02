"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau. Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tổng điểm: mỗi hóa đơn được (số tiền // 10000) điểm. Đệ quy, không vòng lặp."""
    # Base Case: Danh sách rỗng
    if len(bills) == 0:
        return 0
    # Điểm hóa đơn đầu tiên
    points = bills[0] // 10000
    return points + total_points(bills[1:])
    raise NotImplementedError


def count_big(bills, threshold):
    """Số hóa đơn có số tiền >= threshold. Đệ quy, không vòng lặp."""
    # Base Case
    if len(bills) == 0:
        return 0
    #  kiểm tra hóa đơn đầu tiên
    count = 1 if bills[0] >= threshold else 0
    return count + count_big(bills[1:], threshold)
    raise NotImplementedError


def largest(bills):
    """Hóa đơn lớn nhất; lịch sử rỗng trả None. Đệ quy, không vòng lặp, không dùng max()."""
    if len(bills) == 0:
        return None

    if len(bills) == 1:
        return bills[0]

    # Tính giá trị lớn nhất trong phần còn lại
    remaining_largest = largest(bills[1:])

    # so sánh với phần tử đầu tiên
    if bills[0] > remaining_largest:
        return bills[0]

    return remaining_largest
    raise NotImplementedError


def add_bill(bills, amount_text):
    """Thêm hóa đơn vào cuối lịch sử, trả về số tiền. Lỗi (lịch sử giữ nguyên):
    "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"."""

    try:
        amount = int(amount_text)
    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")

    # Kiểm tra giới hạn tiền
    if amount < 1000 or amount > 5000000:
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")

    # Thêm nếu dữ liệu hợp lệ
    bills.append(amount)

    return amount
    raise NotImplementedError


def tier(points):
    """Có sẵn. Hạng thẻ theo điểm: dưới 50 "Thành viên", từ 50 "Bạc", từ 100 "Vàng", từ 200 "Kim cương"."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
