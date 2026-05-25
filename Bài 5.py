

print("===================================================")
print("      KIOSK KHAI BÁO Y TẾ - BỆNH VIỆN SỨC KHỎE VÀNG")
print("===================================================")

print("\nXin chào quý bệnh nhân!")
print("Vui lòng nhập chính xác thông tin theo hướng dẫn.\n")


patient_name = input(
    "Vui lòng nhập đầy đủ họ tên (Ví dụ: Nguyễn Văn A): "
)

patient_id = input(
    "Nhập mã bệnh nhân (Ví dụ: BN1024): "
)

patient_age_input = input(
    "Nhập tuổi bằng số nguyên (Ví dụ: 25): "
)

body_temperature_input = input(
    "Nhập nhiệt độ cơ thể bằng số thực (Ví dụ: 37.5): "
)

heart_rate_input = input(
    "Nhập nhịp tim bằng số nguyên (Ví dụ: 85): "
)

weight_input = input(
    "Nhập cân nặng bằng kg (Ví dụ: 65.5): "
)

symptom_description = input(
    "Mô tả triệu chứng hiện tại: "
)


patient_age = int(patient_age_input)

body_temperature = float(body_temperature_input)

heart_rate = int(heart_rate_input)

weight = float(weight_input)



print("\n")
print("===================================================")
print("            PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("===================================================")

print("Mã bệnh nhân        :", patient_id)
print("Họ tên bệnh nhân    :", patient_name)
print("Tuổi                :", patient_age)

print("-----------------------------------------------")

print("Nhiệt độ cơ thể     :", body_temperature, "độ C")
print("Nhịp tim            :", heart_rate, "nhịp/phút")
print("Cân nặng            :", weight, "kg")

print("-----------------------------------------------")

print("Triệu chứng ban đầu :", symptom_description)

print("===================================================")
print("Thông báo: Tiếp nhận bệnh nhân thành công!")
print("===================================================")



print("\n")
print("=============== SYSTEM DATA LOG =================")

print("patient_name        =", type(patient_name))
print("patient_id          =", type(patient_id))
print("patient_age         =", type(patient_age))
print("body_temperature    =", type(body_temperature))
print("heart_rate          =", type(heart_rate))
print("weight              =", type(weight))
print("symptom_description =", type(symptom_description))

print("=================================================")
print("Tất cả dữ liệu đã được chuẩn hóa thành công.")