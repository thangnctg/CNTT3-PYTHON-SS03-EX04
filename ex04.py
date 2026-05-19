print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")

while True:
    try:
        nhanSu = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
        
        if nhanSu > 0:
            print("[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho", nhanSu, "nhân sự mới!")
            print("--- CHƯƠNG TRÌNH KẾT THÚC ---")
            break
        else:
            print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.")
            
    except ValueError:
        print("[LỖI] Vui lòng nhập số nguyên hợp lệ!")      