# sau khi nhập ngày 0 hệ thống sẽ in thông báo cảnh báo
# sau đó chạy xuống câu lệnh tiếp theo vì không có lệnh dừng nào
# nên số ngày công = 0 sẽ được nhân với 200000 gây sai logic


print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

for employee_number in range(1, 4):
    print("--- Đang xử lý nhân viên số ",employee_number, "---")
    working_days = int(input("Nhập số ngày công trong tháng: "))
    
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
    else:
        bonus_amount = working_days * 200000
        print("-> Đã gửi Email: Chúc mừng đã nhận được", bonus_amount, "VND tiền thưởng!")
    print("-------------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")