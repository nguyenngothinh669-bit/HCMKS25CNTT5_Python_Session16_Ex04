patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def find_patient_index(records, patient_id):
    cleaned_id = patient_id.strip().upper()
    for index in range(len(records)):
        record_parts = records[index].split("-")
        if record_parts[0] == cleaned_id:
            return index
    return -1


def display_records(records):
    print("\n--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        print("--------------------------------------------------------------------------")
        return
        
    for idx, record in enumerate(records, start=1):
        parts = record.split("-")
        patient_id = parts[0]
        patient_name = parts[1]
        birth_year = parts[2]
        diagnose = parts[3]
        print(f"{idx}. [{patient_id}] {patient_name:<20} | Năm sinh: {birth_year} | Chẩn đoán: {diagnose}")
    print("--------------------------------------------------------------------------")


def add_patient(records):
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    
    raw_id = input("Nhập mã bệnh nhân: ")
    if not raw_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return
        
    if find_patient_index(records, raw_id) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return
        
    raw_name = input("Nhập tên bệnh nhân: ")
    if not raw_name.strip():
        print("Tên bệnh nhân không được để trống!")
        return
        
    while True:
        raw_year = input("Nhập năm sinh: ").strip()
        if raw_year.isdigit():
            year_int = int(raw_year)
            if 1900 <= year_int <= 3099:
                break
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        
    raw_diagnosis = input("Nhập chẩn đoán: ")
    if not raw_diagnosis.strip():
        print("Chẩn đoán không được để trống!")
        return

    final_id = raw_id.strip().upper()
    
    cleaned_name = raw_name.replace("-", " ").strip()
    final_name = " ".join(cleaned_name.split()).title()
    
    final_year = str(year_int)
    
    cleaned_diag = raw_diagnosis.replace("-", " ").strip()
    final_diagnosis = " ".join(cleaned_diag.split()).capitalize()

    new_record = f"{final_id}-{final_name}-{final_year}-{final_diagnosis}"
    records.append(new_record)
    print("\nThêm hồ sơ bệnh nhân thành công!")


def update_diagnosis(records):
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    search_id = input("Nhập mã bệnh nhân cần cập nhật: ")
    
    if not search_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return
        
    index = find_patient_index(records, search_id)
    
    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {search_id.strip().upper()}!")
        return
        
    parts = records[index].split("-")
    print(f"\nTìm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")
    
    new_diag = input("Nhập chẩn đoán mới: ")
    if not new_diag.strip():
        print("Chẩn đoán mới không được để trống!")
        return
        
    cleaned_diag = new_diag.replace("-", " ").strip()
    final_diag = " ".join(cleaned_diag.split()).capitalize()
    
    parts[3] = final_diag
    
    records[index] = "-".join(parts)
    print("\nCập nhật chẩn đoán thành công!")


def generate_age_report(records):
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    children = 0
    mature = 0
    elderly = 0
    current_year = 2026
    
    for record in records:
        parts = record.split("-")
        birth_year = int(parts[2])
        age = current_year - birth_year
        
        if age < 16:
            children += 1
        elif 16 <= age <= 60:
            mature += 1
        else:
            elderly += 1
            
    print(f"Trẻ em: {children} bệnh nhân")
    print(f"Trưởng thành: {mature} bệnh nhân")
    print(f"Người cao tuổi: {elderly} bệnh nhân")
    print("--------------------------------------")


def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_records(patient_records)
        elif choice == "2":
            add_patient(patient_records)
        elif choice == "3":
            update_diagnosis(patient_records)
        elif choice == "4":
            generate_age_report(patient_records)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

if __name__ == "__main__":
    main()