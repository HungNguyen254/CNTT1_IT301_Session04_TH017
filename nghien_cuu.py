"""Nghiên cứu mở rộng: so sánh generate_codes (đệ quy) với itertools.product + lọc.

Chạy: python nghien_cuu.py
"""
import itertools
import timeit

import sinh_ma


def codes_with_product(chars, length):
    """Sinh mã bằng itertools.product rồi lọc theo quy tắc hai ký tự cạnh nhau."""
    result = []
    for code in itertools.product(chars, repeat=length):
        ok = True
        for i in range(length - 1):
            if code[i] == code[i + 1]:
                ok = False
        if ok:
            result.append("".join(code))
    return result


def main():
    chars = "0123456789"
    for length in [3, 4, 5]:
        mine = sorted(sinh_ma.generate_codes(chars, length))
        theirs = codes_with_product(chars, length)
        same = mine == theirs
        time_mine = timeit.timeit(
            lambda: sinh_ma.generate_codes(chars, length), number=1)
        time_theirs = timeit.timeit(
            lambda: codes_with_product(chars, length), number=1)
        print(f"Độ dài {length}: {len(mine)} mã | giống nhau: {same} "
              f"| generate_codes: {time_mine:.4f}s | product + lọc: {time_theirs:.4f}s "
              f"| product xét {len(chars) ** length} bộ")


if __name__ == "__main__":
    main()
