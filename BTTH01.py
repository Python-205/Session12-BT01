# ====================================
# SHOPEE CART MANAGEMENT CLI
# ====================================

# Danh sách giỏ hàng ban đầu
cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

# ====================================
# MENU CHÍNH
# ====================================
while True:

    print("\n===== SHOPEE CART MANAGEMENT =====")
    print("1. Xem chi tiết giỏ hàng")
    print("2. Thêm sản phẩm")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm")
    print("5. Thoát")

    choice = input("Nhập lựa chọn của bạn: ")

    # ====================================
    # CHỨC NĂNG 1
    # ====================================
    if choice == "1":

        if len(cart_items) == 0:
            print("Giỏ hàng đang trống.")

        else:

            total_quantity = 0
            total_money = 0

            print("\n===== GIỎ HÀNG =====")

            for index, item in enumerate(cart_items, start=1):

                item_total = item["number"] * item["price"]

                total_quantity += item["number"]
                total_money += item_total

                print(
                    f"{index}. "
                    f"ID: {item['id']} | "
                    f"Tên: {item['name']} | "
                    f"Số lượng: {item['number']} | "
                    f"Đơn giá: {item['price']} | "
                    f"Thành tiền: {item_total}"
                )

            print("\nTổng số lượng:", total_quantity)
            print("Tổng tiền:", total_money)

    # ====================================
    # CHỨC NĂNG 2
    # ====================================
    elif choice == "2":

        product_id = input("Nhập mã sản phẩm: ").strip().upper()

        product_name = input("Nhập tên sản phẩm: ").strip()

        number = input("Nhập số lượng: ")

        price = input("Nhập đơn giá: ")

        # Kiểm tra dữ liệu
        if not number.isdigit() or int(number) <= 0:
            print("Số lượng không hợp lệ")
            continue

        if not price.isdigit() or int(price) <= 0:
            print("Đơn giá không hợp lệ")
            continue

        number = int(number)
        price = int(price)

        found = False

        # Kiểm tra sản phẩm đã tồn tại chưa
        for item in cart_items:

            if item["id"] == product_id:

                # Cộng dồn số lượng
                item["number"] += number

                found = True

                print("Đã cộng dồn số lượng sản phẩm")

                break

        # Nếu chưa tồn tại
        if not found:

            new_product = {
                "id": product_id,
                "name": product_name,
                "number": number,
                "price": price
            }

            cart_items.append(new_product)

            print("Thêm sản phẩm thành công")

    # ====================================
    # CHỨC NĂNG 3
    # ====================================
    elif choice == "3":

        product_id = input(
            "Nhập mã sản phẩm cần cập nhật: "
        ).strip().upper()

        new_number = input(
            "Nhập số lượng mới: "
        )

        # Kiểm tra dữ liệu
        if not new_number.isdigit() or int(new_number) <= 0:
            print("Số lượng không hợp lệ")
            continue

        new_number = int(new_number)

        found = False

        for item in cart_items:

            if item["id"] == product_id:

                item["number"] = new_number

                found = True

                print("Cập nhật số lượng thành công")

                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    # ====================================
    # CHỨC NĂNG 4
    # ====================================
    elif choice == "4":

        product_id = input(
            "Nhập mã sản phẩm cần xóa: "
        ).strip().upper()

        found = False

        for item in cart_items:

            if item["id"] == product_id:

                cart_items.remove(item)

                found = True

                print("Xóa sản phẩm thành công")

                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    # ====================================
    # CHỨC NĂNG 5
    # ====================================
    elif choice == "5":

        print("Thoát chương trình.")
        break

    # ====================================
    # MENU KHÔNG HỢP LỆ
    # ====================================
    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5.")