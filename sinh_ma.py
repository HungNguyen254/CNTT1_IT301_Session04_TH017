"""Sinh mã quà tặng cho chiến dịch khuyến mãi của ví MoMo."""


LIMIT = 100000


def clean_chars(chars):
    """List ký tự dùng để sinh mã: bỏ khoảng trắng, đổi sang chữ in hoa, mỗi ký tự một lần, xếp tăng dần."""
    result = []
    text = chars
    if isinstance(text, list):
        text = "".join(text)
    for ch in text.upper():
        if ch != " " and ch not in result:
            result.append(ch)
    result.sort()
    return result


def count_codes(chars, length):
    """Số mã dài length ký tự lấy từ chars, hai ký tự đứng cạnh nhau không trùng nhau.

    Viết bằng đệ quy theo độ dài:
    - Trường hợp cơ sở: độ dài 0 có đúng 1 mã là chuỗi rỗng; độ dài 1 có len(chars) mã.
    - Phần ghép: mỗi mã dài L - 1 nối thêm được (len(chars) - 1) ký tự mới
      (trừ chính ký tự đứng cuối của mã đó, vì hai ký tự cạnh nhau không trùng).
    - Tiến về cơ sở: mỗi lần gọi giảm length đi 1.
    """
    clean_list = clean_chars(chars)
    if length <= 0:
        return 1
    if length == 1:
        return len(clean_list)
    return count_codes(clean_list, length - 1) * (len(clean_list) - 1)


def generate_codes(chars, length):
    """List mọi mã dài length ký tự theo quy tắc của count_codes, xếp tăng dần theo thứ tự từ điển.

    Viết bằng đệ quy theo độ dài:
    - Trường hợp cơ sở: độ dài 0 trả về list chứa đúng chuỗi rỗng.
    - Phần ghép: mỗi ký tự c nối vào trước mỗi mã nhỏ hơn (để c đứng đầu, quyết định thứ tự từ điển).
    - Tiến về cơ sở: mỗi lần gọi giảm length đi 1.
    """
    clean_list = clean_chars(chars)
    if length <= 0:
        return [""]
    if length == 1:
        return list(clean_list)
    smaller_codes = generate_codes(clean_list, length - 1)
    result = []
    for ch in clean_list:
        for code in smaller_codes:
            if code == "" or code[0] != ch:
                result.append(ch + code)
    result.sort()
    return result


def codes_message(chars, length):
    """Thông báo cho bộ phận khuyến mãi."""
    clean_list = clean_chars(chars)
    if length <= 0 or len(clean_list) == 0:
        return "Cấu hình mã không hợp lệ."
    total = count_codes(clean_list, length)
    if total == 0:
        return "Không sinh được mã nào với cấu hình này."
    if total > LIMIT:
        return "Có " + str(total) + " mã, vượt giới hạn " + str(LIMIT) + " mã mỗi lần sinh."
    codes = generate_codes(clean_list, length)
    all_pattern_codes = all_combinations(clean_list, length)
    all_pattern_codes.sort()
    examples = ", ".join(all_pattern_codes[:3])
    return "Đã sinh " + str(len(codes)) + " mã, ví dụ: " + examples


def all_combinations(chars, length):
    """Hàm phụ: list mọi cách ghép length ký tự từ chars, KHÔNG áp dụng quy tắc hai ký tự cạnh nhau."""
    if length <= 0:
        return [""]
    if length == 1:
        return list(chars)
    smaller = all_combinations(chars, length - 1)
    result = []
    for ch in chars:
        for code in smaller:
            if code == "" or code[0] != ch:
                result.append(ch + code)
    return result


if __name__ == "__main__":
    print(codes_message("AB12", 3))
    print(generate_codes("AB12", 2))
    print(codes_message(" b a 1 a ", 2))
    print(codes_message("7", 3))
    print(codes_message("0123456789", 12))
    print(codes_message("", 4))
    print("Số mã dài 8 từ chữ A-Z và số 0-9:", count_codes("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", 8))
