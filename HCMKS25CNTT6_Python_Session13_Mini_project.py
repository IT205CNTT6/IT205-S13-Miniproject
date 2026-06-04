parking_list = []
next_id = 1

while True:

    print("\n===== SMART PARKING SYSTEM =====")
    print("1. Check-in xe")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out xe")
    print("5. Thoát")

    choice = int(input("Nhập lựa chọn: "))

    match choice:
        case 1:

            plate = input("Nhập biển số xe: ").strip().upper()

            if plate == "":
                print("ERR-02: Biển số không được để trống!")
                continue
            duplicate = False
            for vehicle in parking_list:
                if vehicle["plate"] == plate:
                    duplicate = True
                    break

            if duplicate:
                print("ERR-03: Biển số đã tồn tại trong bãi!")
                continue

            while True:
                vehicle_type = input("Nhập loại xe (1-Xe máy | 2-Ô tô): ")

                if not vehicle_type.isdigit():
                    print("ERR-01: Dữ liệu không hợp lệ!")
                    continue

                vehicle_type = int(vehicle_type)
                if vehicle_type in [1, 2]:
                    break
                print("ERR-01: Chỉ được nhập 1 hoặc 2!")

            while True:
                entry_time = input("Nhập giờ vào (0-23): ")

                if not entry_time.isdigit():
                    print("ERR-01: Dữ liệu không hợp lệ!")
                    continue

                entry_time = int(entry_time)
                if 0 <= entry_time <= 23:
                    break
                print("ERR-01: Giờ không hợp lệ!")

            if vehicle_type == 1:
                vehicle_name = "Xe máy"
            else:
                vehicle_name = "Ô tô"

            parking_list.append(
                {
                    "id": next_id,
                    "plate": plate,
                    "type": vehicle_name,
                    "entry_time": entry_time
                }
            )
            next_id += 1
            print("Check-in thành công!")

        case 2:

            if len(parking_list) == 0:
                print("ERR-05: Bãi xe hiện đang trống!")
            else:
                print("\nDANH SÁCH XE TRONG BÃI")
                print("-" * 60)

                print(
                    f"{'ID':<5}"
                    f"{'BIỂN SỐ':<15}"
                    f"{'LOẠI XE':<15}"
                    f"{'GIỜ VÀO':<10}")

                print("-" * 60)
                for vehicle in parking_list:

                    print(
                        f"{vehicle['id']:<5}"
                        f"{vehicle['plate']:<15}"
                        f"{vehicle['type']:<15}"
                        f"{vehicle['entry_time']:<10}")

        case 3:

            plate = input("Nhập biển số cần tìm: ").strip().upper()

            if plate == "":
                print("ERR-02: Biển số không được để trống!")
                continue

            found_vehicle = None
            for vehicle in parking_list:
                if vehicle["plate"] == plate:
                    found_vehicle = vehicle
                    break

            if found_vehicle is None:
                print("ERR-04: Không tìm thấy xe!")
            else:
                print("\nTHÔNG TIN XE")
                print(found_vehicle)

        case 4:

            plate = input("Nhập biển số cần check-out: ").strip().upper()
            if plate == "":
                print("ERR-02: Biển số không được để trống!")
                continue

            found_vehicle = None
            for vehicle in parking_list:
                if vehicle["plate"] == plate:
                    found_vehicle = vehicle
                    break

            if found_vehicle is None:
                print("ERR-04: Không tìm thấy xe!")
                continue

            while True:
                exit_time = input("Nhập giờ ra (0-23): ")

                if not exit_time.isdigit():
                    print("ERR-01: Dữ liệu không hợp lệ!")
                    continue

                exit_time = int(exit_time)
                if not (0 <= exit_time <= 23):
                    print("ERR-01: Giờ không hợp lệ!")
                    continue

                if exit_time < found_vehicle["entry_time"]:
                    print( "ERR-06: Giờ ra phải lớn hơn hoặc bằng giờ vào!")
                    continue
                break

            parking_hours = (exit_time - found_vehicle["entry_time"])

            if parking_hours == 0:
                parking_hours = 1

            if found_vehicle["type"] == "Xe máy":
                fee = parking_hours * 5000
            else:
                fee = parking_hours * 20000

            print("\n===== HÓA ĐƠN THANH TOÁN =====")
            print(f"ID: {found_vehicle['id']}")
            print(f"Biển số: {found_vehicle['plate']}")
            print(f"Loại xe: {found_vehicle['type']}")
            print(f"Giờ vào: {found_vehicle['entry_time']}")
            print(f"Giờ ra: {exit_time}")
            print(f"Số giờ gửi: {parking_hours}")
            print(f"Phí gửi xe: {fee:,} VNĐ")

            parking_list.remove(found_vehicle)
            print("Check-out thành công!")

        case 5:

            print("Thoát chương trình!")
            break
        case _:

            print("ERR-01: Lựa chọn không hợp lệ!")