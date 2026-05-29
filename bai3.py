product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True: 
    choice = input("""
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình 
Mời bạn chọn chức năng(1-5): """)

    choice = int(choice)
    match choice:
        case 1 :
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang rỗng")
            else:
                print("Danh sách sản phẩm hiện tại: ")
                for index, product in enumerate(product_list) :
                    print(f"{index + 1}. Mã sản phẩm: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}")
                print()
        case 2: 
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            is_duplicate = False
            for product in product_list:
                if product["product_id"] == product_id:
                    is_duplicate = True
                    break
            if is_duplicate:
                print("Mã sản phẩm đã tồn tại, vui lòng nhập mã khác")
                continue 
            
            product_name = input("Nhập tên sản phẩm: ").strip()

            price = input("Nhập giá sản phẩm: ")
            if not price.isdigit() or int(price) <= 0:
                print("Số vừa nhập không phải số nguyên dương")
                continue
            price = int(price)

            quantity = input("Nhập số lượng sản phẩm: ")
            if not quantity.isdigit() or int(quantity) <= 0:
                print("Số vừa nhập không phải số nguyên dương")
                continue
            quantity = int(quantity)
            
            product_list.append({
                "product_id": product_id,
                "product_name":product_name,
                "price": price,
                "quantity": quantity
            })
            print("Thêm sản phẩm thành công")
        case 3: 
            update_product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            for product in product_list:
                if update_product_id == product["product_id"]:
                    print("Tìm thấy thông tin sản phẩm cần cập nhật")
                    print(f"Mã sản phẩm: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}")
                    product_name = input("Nhập tên sản phẩm cần cập nhật: ").strip()

                    price = input("Nhập giá sản phẩm: ")
                    if not price.isdigit() or int(price) <= 0:
                        print("Số vừa nhập không phải số nguyên dương")
                        break
                    price = int(price)

                    quantity = input("Nhập số lượng sản phẩm: ")
                    if not quantity.isdigit() or int(quantity) <= 0:
                        print("Số vừa nhập không phải số nguyên dương")
                        break

                    quantity = int(quantity)
                    product["product_name"] = product_name
                    product["price"] = price
                    product["quantity"] = quantity
                    print("Cập nhật sản phẩm thành công")
                    break
            else :
                print("Không tìm thấy mã sản phẩm!") 
        case 4:
            delete_product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            for product in product_list:
                if delete_product_id == product["product_id"]:
                    print("Tìm thấy thông tin sản phẩm cần xóa: ")
                    print(f"Mã sản phẩm: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}")
                    product_list.remove(product)
                    print("Xóa sản phẩm thành công")
                    break
            else :
                print("Không tìm thấy mã sản phẩm cần xóa!")
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")

