

print("=" * 60)
print("      TECHCORP - KIOSK HR TỰ PHỤC VỤ")
print("=" * 60)



while True:

    print("\nNHẬP THÔNG TIN NHÂN VIÊN")
    print("-" * 60)
    while True:
        employee_id = input(
            "Nhập mã nhân viên (VD: NV001): "
        ).strip()

        if employee_id != "":
            break

        print(" Mã nhân viên không được để trống!")

    while True:
        full_name = input(
            "Nhập họ và tên nhân viên: "
        ).strip()

        if full_name != "":
            break

        print(" Họ tên không được để trống!")

    while True:
        department = input(
            "Nhập phòng ban (VD: IT, HR, Marketing): "
        ).strip()

        if department != "":
            break

        print(" Phòng ban không được để trống!")
    while True:

        try:
            base_salary = float(
                input("Nhập lương cơ bản (>0): ")
            )

            if base_salary > 0:
                break

            print(" Lương phải lớn hơn 0!")

        except:
            print(" Dữ liệu không hợp lệ! Vui lòng nhập số.")

    while True:

        try:
            kpi_score = float(
                input("Nhập điểm KPI (1.0 → 5.0): ")
            )

            if 1.0 <= kpi_score <= 5.0:
                break

            print(" KPI phải từ 1.0 đến 5.0!")

        except:
            print(" KPI phải là số!")
    while True:

        try:
            working_days = int(
                input("Nhập số ngày công (>0): ")
            )

            if working_days > 0:
                break

            print(" Số ngày công phải lớn hơn 0!")

        except:
            print(" Ngày công phải là số nguyên!")

    print("\n" + "=" * 60)
    print("           HỒ SƠ NHÂN SỰ ĐIỆN TỬ")
    print("=" * 60)

    print(f"Mã nhân viên : {employee_id}")
    print(f"Họ và tên    : {full_name}")
    print(f"Phòng ban    : {department}")
    print(f"Lương cơ bản : {base_salary:,.0f} VNĐ")
    print(f"Điểm KPI     : {kpi_score}")
    print(f"Ngày công    : {working_days}")

    print("=" * 60)
    print("\nSYSTEM LOG")
    print("-" * 60)

    print("employee_id =", employee_id,
          "| type =", type(employee_id))

    print("full_name =", full_name,
          "| type =", type(full_name))

    print("department =", department,
          "| type =", type(department))

    print("base_salary =", base_salary,
          "| type =", type(base_salary))

    print("kpi_score =", kpi_score,
          "| type =", type(kpi_score))

    print("working_days =", working_days,
          "| type =", type(working_days))

    while True:

        continue_choice = input(
            "\nTiếp tục nhập nhân viên khác? (y/n): "
        ).lower().strip()

        if continue_choice in ["y", "n"]:
            break

        print(" Chỉ được nhập y hoặc n!")

    if continue_choice == "n":
        print("\n Đã đóng Kiosk HR.")
        print(" Hẹn gặp lại!")
        break