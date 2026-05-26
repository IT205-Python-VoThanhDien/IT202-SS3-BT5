print("=== KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI ===")

while True:
    print("\n[Nhập thông tin nhân viên mới]")
    
    employee_id = input("1. Nhập Mã nhân viên (VD: DEV01): ").strip()
    full_name = input("2. Nhập Họ và tên (VD: Nguyen Van A): ").strip()
    
    while True:
        age = int(input("3. Nhập số tuổi (Tuổi >= 18): "))
        if age >= 18:
            break
        print("  [!] LỖI: Tuổi phải từ 18 trở lên. Vui lòng nhập lại!")

    while True:
        salary = float(input("4. Nhập mức lương VNĐ (Số > 0): "))
        if salary > 0:
            break
        print("  [!] LỖI: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")

    while True:
        kpi_score = float(input("5. Nhập điểm KPI (1.0 đến 5.0): "))
        if 1.0 <= kpi_score <= 5.0:
            break
        print("  [!] LỖI: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!")
        
    print("\n" + "="*45)
    print("           HỒ SƠ NHÂN SỰ ĐIỆN TỬ")
    print("="*45)
    print(f"Mã NV     : {employee_id.upper()}")
    print(f"Họ và tên : {full_name.title()}")
    print(f"Tuổi      : {age}")
    print(f"Mức lương : {salary:,.0f} VNĐ")
    print(f"Điểm KPI  : {kpi_score}")
    print("="*45)
    
    print("\n--- SYSTEM LOG ---")
    print(f"employee_id : {type(employee_id)}")
    print(f"full_name   : {type(full_name)}")
    print(f"age         : {type(age)}")
    print(f"salary      : {type(salary)}")
    print(f"kpi_score   : {type(kpi_score)}")
    print("------------------")
    
    tiep_tuc = input("\nBạn có muốn tiếp tục nhập nhân viên khác? (y/n): ").strip().lower()
    if tiep_tuc != 'y':
        print("\nĐã thoát Kiosk. Hẹn gặp lại!")