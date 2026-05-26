'''
Phân tích lỗi:
    Trace code hiện tại:
    Trong vòng lặp for employee_number in range(1, 4):
        Mỗi lần lặp, biến total_budget lại được khởi tạo bằng 0.
        Sau đó cộng thêm lương vừa nhập.
        Kết quả: sau vòng lặp, total_budget chỉ giữ giá trị của lần nhập cuối cùng (vì các lần trước đều bị reset về 0).

    Lỗi logic kinh điển:
        Đây là lỗi khởi tạo biến cộng dồn bên trong vòng lặp.
        Thường đặt biến tích lũy trong vòng lặp, khiến nó bị reset mỗi lần chạy.
        Đúng ra, biến cộng dồn phải được khởi tạo trước vòng lặp để giữ giá trị qua các lần lặp.
'''

# sửa code
print("—— PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ——")

# Khởi tạo chiếc hộp đựng tổng tiền (đặt ngoài vòng lặp)
total_budget = 0

for employee_number in range(1, 4):
    print("Đang xử lý nhân viên số", employee_number)
    
    salary = int(input(" Nhập mức lương (VND): "))
    
    total_budget = total_budget + salary

print("⇒ KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VND")