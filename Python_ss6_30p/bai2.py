total_defective = 0

while True:
    defective = int(input("Nhập số lượng hàng lỗi từ quầy & nhập -1 để kết thúc: "))

    if defective == -1:
        break  
    else:
        total_defective += defective

print(f"Tổng số hàng lỗi thu hồi trong ngày là: {total_defective}")