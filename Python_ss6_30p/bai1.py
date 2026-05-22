inventory = int(input("Nhập số lượng tồn kho: "))

if inventory >= 50:
    print("Tình trạng: Hàng đầy kho")
elif inventory >= 10:   
    print("Tình trạng: Mức an toàn")
else:                   
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")