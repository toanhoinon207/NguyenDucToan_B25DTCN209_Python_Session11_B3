product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 15},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 10}
]

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình""")
    try:
        choice = int(input("Nhập lựa chọn: "))
        if choice == 1:
            if len(product_list) == 0:
                print("\nDanh sách sản phẩm hiện đang trống.")
            else:
                print("\nDanh sách sản phẩm hiện tại:")
                for index, product in enumerate(product_list, start = 1):
                    print(f"{index}. Mã SP: {product["product_id"]} | Tên: {product["product_name"]} | Giá: {product["price"]} | Số lượng: {product["quantity"]}")
        elif choice == 2:
            product_id = input("\nNhập mã sản phẩm: ").strip().upper()
            is_duplicate = False
            for product in product_list:
                if product["product_id"] == product_id:
                    is_duplicate = True
                    break
            if is_duplicate:
                print("Mã sản phẩm bị trùng")
                continue
            product_name = input("Nhập tên sản phẩm: ")
            price = int(input("Nhập giá sản phẩm: "))
            if price <= 0:
                print("Giá không hợp lệ")
                continue
            quantity = int(input("Nhập số lượng sản phẩm: "))
            if quantity <= 0:
                print("Số lượng không hợp lệ")
                continue
            new_product = {
                "product_id": product_id,
                "product_name": product_name,
                "price": price,
                "quantity": quantity 
            }
            product_list.append(new_product)
            print("Thêm sản phẩm thành công")
        elif choice == 3:
            update_id = input("\nNhập mã sản phẩm cần cập nhật: ").strip().upper()
            found = False
            for product in product_list:
                if product["product_id"] == update_id:
                    found = True
                    new_name = input("Nhập tên sản phẩm mới: ")
                    new_price = int(input("Nhập giá sản phẩm mới: "))
                    if new_price <= 0:
                        print("Giá không hợp lệ")
                        break
                    new_quantity = int(input("Nhập số lượng sản phẩm mới: "))
                    if new_quantity <= 0:
                        print("Số lượng không hợp lệ")
                        break
                    product["product_name"] = new_name
                    product["price"] = new_price
                    product["quantity"] = new_quantity
                    break
            if found == False:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")
        elif choice == 4:
            delete_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            found = False
            for product in product_list:
                if product["product_id"] == delete_id:
                    product_list.remove(product)
                    found = True
                    break
            if found == False:
                print("Không tìm thấy mã sản phẩm cần xoá!")
        elif choice == 5:
            print("Thoát chương trình. Sau đó dừng chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!") 
    except:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")