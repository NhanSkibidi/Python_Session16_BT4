from datetime import datetime

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def display_records(records):
    """Hiển thị danh sách hồ sơ bệnh án"""
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
    else:
        print("--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
        for idx, rec in enumerate(records, start=1):
            pid, name, year, diagnosis = rec.split("-")
            print(f"{idx}. [{pid}] {name:<15} | Năm sinh: {year} | Chẩn đoán: {diagnosis}")
        print("--------------------------------------------------------------------------")

def find_patient_index(records, patient_id):
    """Tìm index bệnh nhân theo mã BN"""
    pid = patient_id.strip().upper()
    for idx, rec in enumerate(records):
        if rec.startswith(pid):
            return idx
    return -1

def add_patient(records):
    """Thêm hồ sơ bệnh nhân mới"""
    print("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    pid = input("Nhập mã bệnh nhân: ").strip().upper()
    if not pid:
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(records, pid) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip().title().replace("-", " ")
    if not name:
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        year = input("Nhập năm sinh: ").strip()
        if not year.isdigit():
            print("Năm sinh không hợp lệ, vui lòng nhập lại!")
            continue
        year_int = int(year)
        current_year = datetime.now().year
        if year_int < 1900 or year_int > current_year:
            print("Năm sinh không hợp lệ, vui lòng nhập lại!")
            continue
        break

    diagnosis = input("Nhập chẩn đoán: ").strip().capitalize().replace("-", " ")
    if not diagnosis:
        print("Chẩn đoán bệnh không được để trống!")
        return

    new_record = f"{pid}-{name}-{year}-{diagnosis}"
    records.append(new_record)
    print("Thêm hồ sơ bệnh nhân thành công!")

def update_diagnosis(records):
    """Cập nhật chẩn đoán theo mã BN"""
    print("--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    pid = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    if not pid:
        print("Mã bệnh nhân không được để trống!")
        return
    idx = find_patient_index(records, pid)
    if idx == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {pid}!")
        return
    parts = records[idx].split("-")
    print(f"Tìm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")
    new_diag = input("Nhập chẩn đoán mới: ").strip().capitalize().replace("-", " ")
    if not new_diag:
        print("Chẩn đoán bệnh không được để trống!")
        return
    parts[3] = new_diag
    records[idx] = "-".join(parts)
    print("Cập nhật chẩn đoán thành công!")

def generate_age_report(records):
    """Báo cáo phân loại theo độ tuổi"""
    print("--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    current_year = datetime.now().year
    child = adult = senior = 0
    for rec in records:
        _, _, year, _ = rec.split("-")
        age = current_year - int(year)
        if age < 16:
            child += 1
        elif age <= 60:
            adult += 1
        else:
            senior += 1
    print(f"Trẻ em: {child} bệnh nhân")
    print(f"Trưởng thành: {adult} bệnh nhân")
    print(f"Người cao tuổi: {senior} bệnh nhân")
    print("--------------------------------------")

def main():
    while True:
        print("""
===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình
================================================== 
""")
        try:
            choice = int(input("Chọn chức năng (1-5): "))
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
            continue

        match choice:
            case 1:
                display_records(patient_records)
            case 2:
                add_patient(patient_records)
            case 3:
                update_diagnosis(patient_records)
            case 4:
                generate_age_report(patient_records)
            case 5:
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

main()
