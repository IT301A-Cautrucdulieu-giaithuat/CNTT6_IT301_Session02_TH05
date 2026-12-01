"""Nghiệp vụ nhật ký quẹt thẻ ra vào tòa nhà văn phòng Viettel Tower.

Mỗi lượt quẹt là một list: [mã thẻ, giờ quẹt tính bằng phút từ 00:00]. Nhật ký xếp theo thời gian, cũ trước mới sau.
"""
import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Nhật ký giả lập n lượt (xếp theo thời gian) dùng để đo hiệu năng."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> "08:05"."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    """Đổi "HH:MM" thành số phút từ 00:00. Sai dạng hoặc ngoài 00:00-23:59 báo
    ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")."""
    loi = "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"
    s = text.strip()
    if len(s) != 5 or s[2] != ":":
        raise ValueError(loi)
    gio_str = s[:2]
    phut_str = s[3:]
    if not gio_str.isdigit() or not phut_str.isdigit():
        raise ValueError(loi)
    gio = int(gio_str)
    phut = int(phut_str)
    if gio < 0 or gio > 23 or phut < 0 or phut > 59:
        raise ValueError(loi)
    return gio * 60 + phut


def latest(logs, k):
    """List k lượt gần nhất, mới nhất trước (ít hơn k thì trả tất cả); không làm đổi logs."""
    # Chỉ duyệt lùi tối đa k phần tử cuối nên tốn O(k) thời gian và O(k) bộ nhớ phụ
    if k <= 0:
        return []
    n = len(logs)
    so_luong = k if k < n else n
    ket_qua = []
    for i in range(n - 1, n - 1 - so_luong, -1):
        ket_qua.append(logs[i])
    return ket_qua


def add_swipe(logs, card, time_text):
    """Ghi lượt quẹt vào cuối nhật ký, trả về lượt mới. Lỗi (nhật ký giữ nguyên):
    "Mã thẻ phải gồm VT và 4 chữ số", thông báo của parse_time,
    "Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)"."""
    ma_the = card.strip().upper()
    if len(ma_the) != 6 or ma_the[:2] != "VT" or not ma_the[2:].isdigit():
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    phut = parse_time(time_text)
    if len(logs) > 0 and phut < logs[-1][1]:
        gio_cuoi = to_text(logs[-1][1])
        raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({gio_cuoi})")

    # Thêm vào cuối list mất O(1)
    luot_moi = [ma_the, phut]
    logs.append(luot_moi)
    return luot_moi


def count_card(logs, card):
    """Số lượt quẹt của một thẻ (không phân biệt hoa thường)."""
    # Duyệt 1 vòng qua n lượt: thời gian O(n), bộ nhớ phụ O(1)
    ma_the = card.strip().upper()
    dem = 0
    for log in logs:
        if log[0].upper() == ma_the:
            dem += 1
    return dem


def busiest_hour(logs):
    """(giờ đông nhất 0-23, số lượt trong giờ đó); bằng nhau lấy giờ sớm hơn; nhật ký rỗng trả (None, 0).
    Dùng một list 24 bộ đếm: bộ nhớ phụ không tăng theo số lượt."""
    if len(logs) == 0:
        return (None, 0)

    # Mảng đếm cố định 24 giờ nên bộ nhớ phụ luôn là O(1)
    dem_gio = [0] * 24
    for log in logs:
        gio = log[1] // 60
        dem_gio[gio] += 1

    gio_max = 0
    luot_max = dem_gio[0]
    for h in range(1, 24):
        if dem_gio[h] > luot_max:
            luot_max = dem_gio[h]
            gio_max = h
    return (gio_max, luot_max)


def benchmark(sizes, number=10):
    """Đo bằng timeit trên make_big_logs(n) với từng n trong sizes. Trả về list bộ
    (n, ms một lần count_card(logs, "VT1000"), ms một lần busiest_hour(logs))."""
    ket_qua = []
    for n in sizes:
        logs = make_big_logs(n)
        t_dem = timeit.timeit(lambda: count_card(logs, "VT1000"), number=number)
        t_gio = timeit.timeit(lambda: busiest_hour(logs), number=number)
        ms_dem = (t_dem / number) * 1000
        ms_gio = (t_gio / number) * 1000
        ket_qua.append((n, ms_dem, ms_gio))
    return ket_qua