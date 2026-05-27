cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("""\n
    ==========================================
    SHOPEE CART MANAGEMENT SYSTEM
    ==========================================
    1. Xem chi tiêt giỏ hàng & Tính tổng tiên
    2. Thêm sản phẩm mới / Cộng dôn sô lượng
    3. Cập nhật sô lượng của một sản phẩm
    4. Xóa Sản phẩm khỏi giỏ hàng
    5. Thoát chương trình
    ==========================================
    """)

    choose = input("Mời bạn chọn chức năng ")
    if not choose.isdigit():
        print("Vui lòng nhập lựa chọn (1-5)")
        continue
    
    match int(choose):
        case 1:
            sum_total = 0
            total_quantity = 0
            print("-- CHI TIẾT GIỎ HÀNG --")
            print(f"{'STT':<3} | {'Mã SP':<5} | {'Tên Sản Phẩm':<30} | {'SL':<3} | {'Đơn Giá':<20} | {'Thành Tiền':<20}")
            for index, item in enumerate(cart_items, start=1):
                item_id = item[0]
                item_name = item[1]
                quantity = item[2]
                price = item[3]
                total = quantity * price
                sum_total += total
                total_quantity += quantity
                print(f"{index:<3} | {item_id:<5} | {item_name:<30} | {quantity:<3} | {f'{price:,}đ':<20} | {f'{total:,}đ':<20}")
            print("Tổng số lượng sản phẩm:", total_quantity)
            print(f"TỔNG TIỀN THANH TOÁN {sum_total:,} VNĐ")
        case 2:
            add_item_id = input("Nhập mã sản phầm cần thêm: ")
            add_item_name = input("Nhập tên sản phầm cần thêm: ")
            add_quantity = input("Nhập số lượng: ")
            add_price = input("Nhập đơn giá: ")
            new_item = []
            found = False
            for item in cart_items:
                if item[0] == add_item_id:
                    item[2] += add_quantity
                    found = True
                    print("Đã cộng dồn số lượng")
                    break

            if not found:
                new_item =[
                    add_item_id,
                    add_item_name,
                    add_quantity,
                    add_price
                ]
                cart_items.append(new_item)
                print("Đã thêm sản phẩm mới vào giỏ hàng!")

        case 3:
            update_id = input("Nhập mã sản phẩm cần sửa: ")
            found = False
            
            for item in cart_items:
                if item[0] == update_id:
                    update_quantity = int(input("Nhập số lượng sản phẩm: "))
                    if update_quantity < 0:
                        print("Số lượng cần cập nhất phải >= 0")
                        continue
                    found = True
                    item[2] = update_quantity
                    print("Đã cập nhật số lượng thành công!")
                    break
            if item[0] != update_id:
                    print("Sản phẩm không tồn tại!")
                    continue
        
        case 4:
            delete_id = input("Nhập mã sản phẩm cần xóa: ")

            for index, item in enumerate(cart_items):
                if item[0] == delete_id:
                    cart_items.pop(index)
                    print("Đã xóa sản phẩm thành công!")
                    break
            if item[0] != delete_id:
                    print("Sản phẩm không tồn tại!")
                    continue
            
        case 5:
            print("Đang thoát chương trình!")
            break
