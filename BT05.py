patient_name = input("Nhập vào tên của bệnh nhân: ")
patient_age = int(input("Nhập vào tuổi của bệnh nhân: "))
spo2_level = int(input("Nhập vào nồng độ oxy trong máu: "))
heart_rate = int(input("Nhập vào Nhịp tim: "))
has_insurance = input("Bạn có thẻ BHYT không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): ")

if patient_age < 0 or spo2_level < 0 or heart_rate < 0:
    print("Dữ liệu nhập vào không hợp lệ")
else:
    is_correct_input = True
    if patient_age > 150:
        print("Tuổi không hợp lệ")
        is_correct_input = False

    if spo2_level > 100:
        print("Nồng độ oxy trong máu không hợp lệ. Chỉ từ (0-100)")
        is_correct_input = False

    if has_insurance != "yes" and has_insurance != "no":
        print("Câu trả lời thẻ BHYT không hợp lệ")
        is_correct_input = False

if is_correct_input == True:
    triage = ""
    advanced_fees = 0

    if spo2_level <= 90 or heart_rate >= 120:
        triage = "Báo động ĐỎ (Cấp cứu khẩn)"
    elif (spo2_level >= 90 and spo2_level <= 95) or (heart_rate >= 100 and heart_rate <= 120):
        triage = "Báo động VÀNG (Theo dõi sát)"
    else:
        triage = "XANH (Khám thường)"

    if has_insurance == "yes":
        advanced_fees = 250000
    elif patient_age < 6 or patient_age > 80:
        advanced_fees = 0
    else:
        advanced_fees = 500000

    
    print("\n--------------- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---------------")
    print(f"    Họ tên: {patient_name}")
    print(f"    Tuổi: {patient_age} tuổi")
    print(f"    Nồng độ oxy trong máu: {spo2_level}%")
    print(f"    Nhịp tim: {heart_rate} nhịp/phút")
    print(f"    Có BHYT: {'Có' if has_insurance == 'yes' else 'Không'}")
    print(f"    Phân luồng: {triage}")
    print(f"    Viện phí: {advanced_fees} VNĐ")
    print("--------------------------------------------------------")

    print("\n\n--------------- LOG HỆ THỐNG ---------------")
    print(f"    patient_name: {type(patient_name)}")
    print(f"    patient_age: {type(patient_age)}")
    print(f"    spo2_level: {type(spo2_level)}")
    print(f"    heart_rate: {type(heart_rate)}")
    print(f"    triage: {type(triage)}")
    print(f"    advanced_fees: {type(advanced_fees)}")
    print("---------------------------------------------")