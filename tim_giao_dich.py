"""Tra cứu giao dịch theo mã cho tổng đài chăm sóc khách hàng ví MoMo."""


def normalize(code):
    """Có sẵn. Chuẩn hóa mã giao dịch: bỏ khoảng trắng hai đầu, đổi sang chữ in hoa."""
    return code.strip().upper()


def find_transaction(codes, target, index=0):
    """Vị trí (bắt đầu từ 0) của giao dịch đầu tiên, tính từ vị trí index, có mã bằng target sau khi chuẩn hóa; không có thì -1."""
    if index >= len(codes):
        return -1
    if normalize(codes[index]) == normalize(target):
        return index
    return find_transaction(codes, target, index + 1)


def count_matches(codes, target, index=0):
    """Số giao dịch, tính từ vị trí index, có mã bằng target sau khi chuẩn hóa."""
    if index >= len(codes):
        return 0

    current_match = normalize(codes[index]) == normalize(target)
    return int(current_match) + count_matches(codes, target, index + 1)


def search_message(codes, target):
    """Thông báo cho nhân viên tổng đài."""
    normalized_target = normalize(target)
    if not normalized_target:
        return "Mã giao dịch trống, vui lòng nhập lại."

    position = find_transaction(codes, normalized_target)
    if position == -1:
        return f"Không tìm thấy giao dịch {normalized_target}."

    matches = count_matches(codes, normalized_target)
    message = f"Tìm thấy {normalized_target} ở dòng {position + 1}"
    if matches > 1:
        message += f" (mã xuất hiện {matches} lần, cần kiểm tra trùng)"
    return message + "."


if __name__ == "__main__":
    codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
    print(search_message(codes, "MM2403"))
    print(search_message(codes, "mm2405 "))
    print(search_message(codes, "MM2402"))
    print(search_message(codes, "MM9999"))
    print(search_message([], "MM2401"))
    print(search_message(codes, "   "))
