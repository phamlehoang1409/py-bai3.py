records = [
    "BN001 Nguyen Van A 1985 Viem Phoi",
    "BN002 Tran Thi B 1990 Sot Xuat Huyet",
    "BN003 Le Van C 2015 Viem Phe Quan"
]

def display_records(records):
    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    print("\nDANH SÁCH BỆNH NHÂN")

    for i in range(len(records)):
        data = records[i].split("|")
        print(f"{i + 1}. [{data[0]}] {data[1]:15} | Năm sinh: {data[2]} | Chẩn đoán: {data[3]}")


def find_patient_index(records, patient_id):
    for i in range(len(records)):
        data = records[i].split("|")
        if data[0] == patient_id:
            return i
    return -1


def add_patient(records):
    print("\nTHÊM HỒ SƠ BỆNH NHÂN MỚI")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if find_patient_index(records, patient_id) != -1:
        print("\nMã bệnh nhân đã tồn tại")
        return

    name = input("Nhập tên bệnh nhân: ")
    name = name.replace("-", " ").title()

    current_year = 2026

    while True:
        birth_year = input("Nhập năm sinh: ")

        if birth_year.isdigit() == False:
            print("Năm sinh không hợp lệ, vui lòng nhập lại")
            continue

        birth_year = int(birth_year)

        if birth_year < 1900 or birth_year > current_year:
            print("Năm sinh không hợp lệ, vui lòng nhập lại")
            continue

        break

    diagnosis = input("Nhập chẩn đoán: ")
    diagnosis = diagnosis.replace("-", " ").capitalize()

    patient_record = "|".join([
        patient_id,
        name,
        str(birth_year),
        diagnosis
    ])

    records.append(patient_record)

    print("\nThêm hồ sơ bệnh nhân thành công")
    print("Sau khi chuẩn hóa, dữ liệu được lưu là:")
    print(patient_record)


def update_diagnosis(records):
    print("\nCẬP NHẬT CHẨN ĐOÁN THEO MÃ BN")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    index = find_patient_index(records, patient_id)

    if index == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {patient_id}")
        return

    data = records[index].split("|")

    print(f"\nTìm thấy bệnh nhân: {data[1]}")
    print(f"Chẩn đoán hiện tại: {data[3]}")

    new_diagnosis = input("Nhập chẩn đoán mới: ")
    new_diagnosis = new_diagnosis.replace("-", " ").capitalize()

    data[3] = new_diagnosis

    records[index] = "|".join(data)

    print("\nCập nhật chẩn đoán thành công")
    print("Dữ liệu mới được lưu:")
    print(records[index])


def generate_age_report(records):
    current_year = 2026

    tre_em = 0
    truong_thanh = 0
    cao_tuoi = 0

    for record in records:
        data = record.split("|")

        age = current_year - int(data[2])

        if age < 16:
            tre_em += 1
        elif age <= 60:
            truong_thanh += 1
        else:
            cao_tuoi += 1

    print("\nBÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI")
    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {cao_tuoi} bệnh nhân")


while True:
    print("\nHỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL")
    print("1. Xem danh sách hồ sơ bệnh án")
    print("2. Thêm hồ sơ bệnh nhân mới")
    print("3. Cập nhật chẩn đoán theo Mã BN")
    print("4. Báo cáo phân loại theo độ tuổi")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        display_records(records)

    elif choice == "2":
        add_patient(records)

    elif choice == "3":
        update_diagnosis(records)

    elif choice == "4":
        generate_age_report(records)

    elif choice == "5":
        print("Thoát")
        break

    else:
        print("Lựa chọn không hợp lệ")