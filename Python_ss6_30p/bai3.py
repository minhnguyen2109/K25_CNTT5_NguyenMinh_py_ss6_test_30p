inventory = 100

while True:
    export_quantity = int(input("Nhập số lượng muốn xuất: "))
    
    if export_quantity < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
        continue  
    
    if export_quantity > inventory:
        print("Kho không đủ hàng, vui lòng nhập lại!")
        continue  
    
    inventory -= export_quantity 
    print("Xuất kho thành công!")
    print(f"Tồn kho còn lại: {inventory}")
    break  