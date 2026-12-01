"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower. Chạy: python main.py"""
from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Chức năng 1: hỏi số lượt k (số nguyên dương), in k lượt gần nhất "<i>. <HH:MM> | <mã thẻ>"."""
    k_str = input("Số lượt cần xem: ").strip()
    if not k_str.isdigit() or int(k_str) == 0:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return

    k = int(k_str)
    ds = latest(logs, k)
    if len(ds) == 0:
        print("Chưa có lượt quẹt nào.")
        return

    for i in range(len(ds)):
        gio_str = to_text(ds[i][1])
        print(f"{i + 1}. {gio_str} | {ds[i][0]}")


def add_menu(logs):
    """Chức năng 2: hỏi mã thẻ, giờ quẹt; in kết quả hoặc "Lỗi: <thông báo>"."""
    ma_the = input("Mã thẻ: ")
    gio_str = input("Giờ quẹt (HH:MM): ")
    try:
        luot = add_swipe(logs, ma_the, gio_str)
        print(f"Đã ghi lượt {luot[0]} lúc {to_text(luot[1])}. Tổng {len(logs)} lượt.")
    except ValueError as e:
        print(f"Lỗi: {e}")


def search_menu(logs):
    """Chức năng 3, menu phụ: 1 số lượt của một thẻ, 2 giờ đông nhất."""
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    chon = input("Chọn tra cứu: ").strip()
    if chon == "1":
        ma_the = input("Mã thẻ: ")
        so_luot = count_card(logs, ma_the)
        print(f"Thẻ {ma_the.strip().upper()} quẹt {so_luot} lượt.")
    elif chon == "2":
        gio, so_luot = busiest_hour(logs)
        if gio is None:
            print("Chưa có lượt quẹt nào.")
        else:
            print(f"Giờ đông nhất: {gio:02d}:00-{gio:02d}:59 với {so_luot} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian của hai thao tác với n = 20.000, 40.000, 80.000 và tỉ lệ so với n trước đó."""
    rows = benchmark(SIZES)
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    for i in range(len(rows)):
        n, ms_dem, ms_gio = rows[i]
        if i == 0:
            print(f"{n} | {ms_dem:.2f} | {ms_gio:.2f}")
        else:
            prev_dem = rows[i - 1][1]
            prev_gio = rows[i - 1][2]
            ti_le_dem = ms_dem / prev_dem if prev_dem > 0 else 0
            ti_le_gio = ms_gio / prev_gio if prev_gio > 0 else 0
            print(f"{n} | {ms_dem:.2f} (x{ti_le_dem:.1f}) | {ms_gio:.2f} (x{ti_le_gio:.1f})")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    logs = make_logs()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        if chon == "1":
            latest_menu(logs)
        elif chon == "2":
            add_menu(logs)
        elif chon == "3":
            search_menu(logs)
        elif chon == "4":
            benchmark_menu()
        elif chon == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()