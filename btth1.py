# Nhập tổng tiền hóa đơn
tong_tien = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

# Kiểm tra giảm giá
if tong_tien >= 500000:
    giam_gia = tong_tien * 10 / 100
else:
    giam_gia = 0

# Tính tiền phải trả
thanh_toan = tong_tien - giam_gia

# In kết quả
print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print("Số tiền được giảm giá:", int(giam_gia), "VND")
print("Tổng tiền khách phải trả:", int(thanh_toan), "VND")