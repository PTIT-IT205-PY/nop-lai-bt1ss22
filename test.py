import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def show_devices(devices):
    if len(devices) == 0:
        print("Danh sách thiết bị trống.")
        return

    print(f"{'ID':<8}{'Vị trí':<25}{'Cũ':<10}{'Mới':<10}{'Trạng thái':<12}")
    print("-" * 65)

    for d in devices:
        print(f"{d['id']:<8}{d['location']:<25}{d['old_index']:<10}{d['new_index']:<10}{d['status']:<12}")


def find_device(devices, device_id):
    for d in devices:
        if d["id"] == device_id:
            return d
    return None


def input_number(text):
    while True:
        try:
            n = int(input(text))
            if n >= 0:
                return n
            print("Số phải lớn hơn hoặc bằng 0.")
        except ValueError:
            print("Phải nhập số.")


def update_indices(devices):
    device_id = input("Nhập mã thiết bị: ").strip()
    device = find_device(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy thiết bị.")
        logging.error("Không tìm thấy thiết bị.")
        return

    old_index = input_number("Nhập chỉ số cũ: ")

    while True:
        new_index = input_number("Nhập chỉ số mới: ")
        if new_index >= old_index:
            break
        print("ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ.")

    device["old_index"] = old_index
    device["new_index"] = new_index

    print("Cập nhật thành công.")
    logging.info("Đã cập nhật chỉ số điện.")


def activate_alert(devices):
    device_id = input("Nhập mã thiết bị: ").strip()
    device = find_device(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy thiết bị.")
        logging.error("Không tìm thấy thiết bị.")
        return

    if device["status"] == "Overload":
        print("ERR-E04: Thiết bị đã quá tải từ trước.")
        return

    used = device["new_index"] - device["old_index"]

    if used > 5000:
        device["status"] = "Overload"
        print("Đã kích hoạt cảnh báo quá tải.")
        logging.warning("Thiết bị đã chuyển sang trạng thái Overload.")
    else:
        print("Thiết bị chưa vượt quá 5000 kWh.")


def calculate_money(devices):
    total_energy = 0

    for d in devices:
        total_energy += d["new_index"] - d["old_index"]

    price = 3000

    if total_energy >= 50000:
        discount = 0.03
    else:
        discount = 0

    total_money = total_energy * price
    final_money = total_money - total_money * discount

    return total_energy, discount, final_money


def main():
    devices = [
        {"id": "M01", "location": "Mechanical Shop A", "old_index": 1200, "new_index": 4500, "status": "Normal"},
        {"id": "M02", "location": "Assembly Line B", "old_index": 2300, "new_index": 8500, "status": "Overload"}
    ]

    while True:
        print("\n===== SMART ENERGY MONITOR =====")
        print("1. Xem danh sách thiết bị")
        print("2. Cập nhật chỉ số điện")
        print("3. Kích hoạt cảnh báo quá tải")
        print("4. Tính tiền điện")
        print("5. Thoát")

        try:
            choice = int(input("Chọn chức năng: "))

            if choice == 1:
                show_devices(devices)

            elif choice == 2:
                update_indices(devices)

            elif choice == 3:
                activate_alert(devices)

            elif choice == 4:
                total_energy, discount, final_money = calculate_money(devices)
                print("Tổng điện tiêu thụ:", total_energy, "kWh")
                print("Chiết khấu:", discount * 100, "%")
                print("Tiền sau chiết khấu:", final_money, "VND")

            elif choice == 5:
                print("Tạm biệt!")
                break

            else:
                print("Chọn từ 1 đến 5.")

        except ValueError:
            print("Vui lòng nhập số.")


main()