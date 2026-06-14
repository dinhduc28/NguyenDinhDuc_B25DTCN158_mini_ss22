import logging


def show_devices(devices):
    """Hiển thị danh sách thiết bị"""

    if not devices:
        print("\n[INFO] Hệ thống hiện chưa có thiết bị nào.")
        return

    print("\n{:<10}{:<25}{:<15}{:<15}{:<15}".format(
        "ID", "LOCATION", "OLD INDEX", "NEW INDEX", "STATUS"
    ))

    print("-" * 80)

    for device in devices:
        print("{:<10}{:<25}{:<15}{:<15}{:<15}".format(
            device["id"],
            device["location"],
            device["old_index"],
            device["new_index"],
            device["status"]
        ))


def find_device_by_id(devices, device_id):
    """Tìm thiết bị theo mã"""

    for device in devices:
        if device["id"].upper() == device_id.upper():
            return device

    return None


def input_non_negative_number(message):
    """Nhập số >= 0"""

    while True:
        try:
            value = int(input(message))

            if value < 0:
                print("Giá trị phải >= 0. Vui lòng nhập lại!")
                continue

            return value

        except ValueError:
            print("Dữ liệu không hợp lệ. Vui lòng nhập số!")


def update_indices(devices):
    """Cập nhật chỉ số điện"""

    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device_by_id(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy mã thiết bị.")
        logging.error("ERR-E01 - Device not found: %s", device_id)
        return

    while True:
        old_index = input_non_negative_number(
            "Nhập chỉ số cũ: "
        )

        new_index = input_non_negative_number(
            "Nhập chỉ số mới: "
        )

        if new_index < old_index:
            print("ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ.")
            continue

        break

    device["old_index"] = old_index
    device["new_index"] = new_index

    print("Cập nhật chỉ số thành công!")

    logging.info(
        "Updated device %s - old=%s new=%s",
        device_id,
        old_index,
        new_index
    )


def activate_overload(devices):
    """Kích hoạt trạng thái quá tải"""

    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device_by_id(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy mã thiết bị.")
        logging.error("ERR-E01 - Device not found: %s", device_id)
        return

    if device["status"] == "Overload":
        print("ERR-E04: Thiết bị đã ở trạng thái Overload.")
        logging.error("ERR-E04 - Device already overload: %s", device_id)
        return

    consumption = device["new_index"] - device["old_index"]

    if consumption > 5000:
        device["status"] = "Overload"

        print("Đã kích hoạt trạng thái Overload!")

        logging.warning(
            "OVERLOAD ALERT - Device %s consumption=%s kWh",
            device_id,
            consumption
        )
    else:
        print("Thiết bị chưa vượt ngưỡng 5000 kWh.")


def calculate_energy_financials(devices):
    """
    Trả về:
    (
        total_consumption,
        discount_percent,
        final_amount
    )
    """

    total_consumption = 0

    for device in devices:
        total_consumption += (
            device["new_index"] - device["old_index"]
        )

    base_amount = total_consumption * 3000

    discount_percent = 0

    # Sửa lỗi logic:
    # từ 50.000 kWh trở lên phải được giảm 3%
    if total_consumption >= 50000:
        discount_percent = 3

    final_amount = (
        base_amount * (100 - discount_percent)
    ) / 100

    return (
        total_consumption,
        discount_percent,
        final_amount
    )


def main():

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        },
        {
            "id": "M03",
            "location": "Packaging Area",
            "old_index": 1000,
            "new_index": 65000,
            "status": "Normal"
        }
    ]

    while True:

        print("\n========== ENERGY MONITOR SYSTEM ==========")
        print("1. Xem danh sách thiết bị")
        print("2. Cập nhật chỉ số điện")
        print("3. Kích hoạt cảnh báo quá tải")
        print("4. Tính tổng điện & chi phí")
        print("5. Thoát")
        print("===========================================")

        try:
            choice = int(
                input("Chọn chức năng (1-5): ")
            )

        except ValueError:
            print("Lựa chọn không hợp lệ!")
            continue

        if choice == 1:
            show_devices(devices)

        elif choice == 2:
            update_indices(devices)

        elif choice == 3:
            activate_overload(devices)

        elif choice == 4:

            (
                total_consumption,
                discount_percent,
                final_amount
            ) = calculate_energy_financials(devices)

            print("\n===== BÁO CÁO NĂNG LƯỢNG =====")
            print(
                f"Tổng điện tiêu thụ: "
                f"{total_consumption:,} kWh"
            )

            print(
                f"Chiết khấu áp dụng: "
                f"{discount_percent}%"
            )

            print(
                f"Tổng tiền sau chiết khấu: "
                f"{final_amount:,.0f} VND"
            )

        elif choice == 5:
            print("Tạm biệt! Kết thúc chương trình.")
            break

        else:
            print("Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()