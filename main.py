"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")

def _read_input(prompt):
    """Đọc một dòng input; trả về None nếu gặp EOF hoặc ngắt bàn phím."""
    try:
        return input(prompt)
    except (EOFError, KeyboardInterrupt):
        print()
        return None

def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()

    while True:
        show_menu()
        choice = _read_input("Chọn chức năng (1-5): ")
        if choice is None:
            break

        choice = choice.strip()
        if choice == "1":
            # In danh sách yêu cầu đang chờ theo thứ tự FIFO
            for code, phone, amount in queue.requests:
                print(f"{code} | {phone} | {money(amount)}")
            print(f"Đang chờ: {len(queue.requests)} yêu cầu")

        elif choice == "2":
            phone = _read_input("Số điện thoại: ")
            if phone is None:
                break
            amount = _read_input("Số tiền: ")
            if amount is None:
                break
            try:
                code, _, amt = submit(queue, phone, amount)
                print(f"Đã nhận {code}: {money(amt)}.")
            except ValueError as exc:
                print(f"Lỗi: {exc}")

        elif choice == "3":
            k_text = _read_input("Số lượng cần xử lý: ")
            if k_text is None:
                break
            try:
                processed = process(queue, k_text)
                for code, _, amount in processed:
                    print(f"Đã xử lý {code}: {money(amount)}")
            except ValueError as exc:
                print(f"Lỗi: {exc}")

        elif choice == "4":
            # Đo thời gian rút cạn (ngoài phần dựng hàng đợi) và bộ nhớ 80.000 phần tử
            results = bench_drain(SIZES)
            print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
            for n, ms_list, ms_linked, ms_deque in results:
                print(f"{n} | {ms_list:.1f} | {ms_linked:.1f} | {ms_deque:.1f}")
            mem_n = SIZES[-1]
            list_bytes, deque_bytes = memory_report(mem_n)
            print(f"{mem_n} phần tử: list {list_bytes} byte, deque {deque_bytes} byte")

        elif choice == "5":
            print("MoMo cảm ơn bạn!")
            break

        else:
            print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
