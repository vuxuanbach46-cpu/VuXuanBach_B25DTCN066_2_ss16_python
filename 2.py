# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Lập trình viên cố gắng sao chép đơn thuốc sang ngày mới
    new_prescription = list(old_prescription)
    # Cố gắng đổi tên thuốc ở vị trí đầu tiên (index 0) từ Panadol thành Paracetamol
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    # Thêm thuốc mới cho ngày hôm nay
    new_prescription.append("Oresol")
    return new_prescription
    
# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)


# toán tử = không copy dữ liệu để tạo ra 1 value mới mà nó chỉ copy tham chiếu . trỏ tới value đc gán
# chú ý toàn tử = tạo ra valu mới khi sau dấu bằng dùng các phương thức trả về value mới . nếu k có phương thức nào trả về value thì chỉ copy tham chiếu

# new_prescription.append("Oresol") làm thay đổi vì new_prescription = old_prescription dòng này k tạo ra 1 list mới mà nó chỉ tạo thêm 1 biên mới trỏ tới list đó 
# để thực sử tạo ra bản sao mà k phải copy địa chỉ ta dùng các hàm trả về value mới như .copy . list()
# replace không có tác dụng vì replace k thay đổi list gốc mà nó trả về str mới 
# để có thể cập nhật đc tên thuốc mới thì gọi vị trí của panadol và gán lại giá trị .