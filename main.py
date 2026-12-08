"""Chương trình menu dòng lệnh báo cáo ca trụ bơm Petrolimex. Chạy: python main.py"""
from nhat_ky_bom import FUELS, make_log, liters_text, parse_liters, record, report_fast, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PETROLIMEX - BÁO CÁO CA TRỤ BƠM =====")
    print("1. Xem nhật ký bơm")
    print("2. Ghi lần bơm")
    print("3. Báo cáo ca")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    log = make_log()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")
        if choice == "1":
            current = log.head
            while current is not None:
                code, fuel, deciliters = current.value
                print("{} | {} | {} lít".format(code, fuel, liters_text(deciliters)))
                current = current.next
        elif choice == "2":
            fuel = input("Nhiên liệu (RON95, E5, DO): ")
            liters = input("Số lít: ")
            try:
                code, normalized_fuel, deciliters = record(log, fuel, liters)
                print("Đã ghi {}: {} {} lít.".format(
                    code, normalized_fuel, liters_text(deciliters)
                ))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "3":
            threshold_text = input("Ngưỡng (lít): ")
            try:
                threshold = parse_liters(threshold_text)
                totals, largest, over = report_fast(log, threshold)
                print(
                    "RON95: {} lít | E5: {} lít | DO: {} lít".format(
                        *(liters_text(value) for value in totals)
                    )
                )
                if largest is None:
                    print("Lần bơm nhiều nhất: Không có")
                else:
                    print("Lần bơm nhiều nhất: " + largest)
                print(
                    "Từ {} lít trở lên: {}".format(
                        liters_text(threshold), ", ".join(over)
                    )
                )
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "4":
            print("n | bản cũ (ms) | bản mới (ms)")
            for size, slow_ms, fast_ms in benchmark(SIZES):
                print("{} | {:.2f} | {:.2f}".format(size, slow_ms, fast_ms))
        elif choice == "5":
            print("Đã chốt ca. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
