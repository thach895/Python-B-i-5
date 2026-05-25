

patient_name = input(
    "Vui lòng nhập đầy đủ họ tên (Ví dụ: Nguyễn Văn A): "
)

patient_age = int(
    input("Nhập tuổi bằng số nguyên (Ví dụ: 25): ")
)

spo2_level = int(
    input("Nhập chỉ số SpO2 % (Ví dụ: 98): ")
)

heart_rate = int(
    input("Nhập nhịp tim bpm (Ví dụ: 85): ")
)

has_insurance = input(
    "Bạn có thẻ BHYT không? "
    "(Vui lòng chỉ nhập 'yes' hoặc 'no'): "
).lower()


if spo2_level < 90 or heart_rate > 120:

    triage_result = (
        " BÁO ĐỘNG ĐỎ - "
        "Cấp cứu khẩn cấp!"
    )

elif (
    90 <= spo2_level <= 95
    or 100 <= heart_rate <= 120
):

    triage_result = (
        " BÁO ĐỘNG VÀNG - "
        "Cần theo dõi sát."
    )

else:

    triage_result = (
        " XANH - "
        "Khám thường."
    )


base_fee = 500000

if patient_age < 6 or patient_age >= 80:

    hospital_fee = 0

elif has_insurance == "yes":

    hospital_fee = base_fee * 0.5

else:

    hospital_fee = base_fee


print("Họ tên bệnh nhân :", patient_name)
print("Tuổi              :", patient_age)

print("----------------------------------------------")

print("SpO2              :", spo2_level, "%")
print("Nhịp tim          :", heart_rate, "bpm")

print("----------------------------------------------")

print("Kết quả phân luồng:")
print(triage_result)

print("----------------------------------------------")

print("Có BHYT           :", has_insurance)

print("Tạm ứng viện phí  :",
      format(int(hospital_fee), ","),
      "VNĐ")