
cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:

    print("\n")
    print("=" * 60)
    print("           SHOPEE CART MANAGEMENT SYSTEM")
    print("=" * 60)

    print("[1] Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("[2] Thêm sản phẩm mới / Cộng dồn số lượng")
    print("[3] Cập nhật số lượng của một sản phẩm")
    print("[4] Xóa sản phẩm khỏi giỏ hàng")
    print("[5] Thoát chương trình")

    print("=" * 60)

    choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    # CHỨC NĂNG 1
    if choice == "1":

        if len(cart_items) == 0:
            print("\nGiỏ hàng hiện đang trống.")
            continue

        print("\n--- CHI TIẾT GIỎ HÀNG ---")

        print("-" * 90)

        print(
            f"{'STT':<5}"
            f"{'Mã SP':<10}"
            f"{'Tên Sản Phẩm':<30}"
            f"{'SL':<5}"
            f"{'Đơn Giá':<18}"
            f"{'Thành Tiền'}"
        )

        print("-" * 90)

        total_quantity = 0
        total_amount = 0

        for i in range(len(cart_items)):

            product_id = cart_items[i][0]
            product_name = cart_items[i][1]
            quantity = cart_items[i][2]
            price = cart_items[i][3]

            amount = quantity * price

            total_quantity += quantity
            total_amount += amount

            price_text = f"{price:,.0f}đ"
            amount_text = f"{amount:,.0f}đ"

            print(
                f"{i + 1:<5}"
                f"{product_id:<10}"
                f"{product_name:<30}"
                f"{quantity:<5}"
                f"{price_text:<18}"
                f"{amount_text}"
            )

        print("-" * 90)

        print(f"\n=> Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
        print(f"=> TỔNG TIỀN THANH TOÁN: {total_amount:,.0f}đ")

    # CHỨC NĂNG 2
    elif choice == "2":

        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        product_name = input("Nhập tên sản phẩm: ").strip()

        try:
            quantity = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))

            if quantity <= 0 or price < 0:
                print("Lỗi: Số lượng hoặc đơn giá không hợp lệ!")
                continue

        except ValueError:
            print("Lỗi: Vui lòng nhập số hợp lệ!")
            continue

        found = False

        for item in cart_items:

            if item[0] == product_id:

                item[2] += quantity

                found = True

                print("Đã cộng dồn số lượng vào sản phẩm hiện có.")

                break

        if not found:

            cart_items.append(
                [product_id, product_name, quantity, price]
            )

            print("Đã thêm sản phẩm mới vào giỏ hàng.")

    # CHỨC NĂNG 3
    elif choice == "3":

        product_id = input(
            "Nhập mã sản phẩm cần cập nhật: "
        ).strip().upper()

        try:
            new_quantity = int(
                input("Nhập số lượng mới: ")
            )

            if new_quantity <= 0:
                print("Lỗi: Số lượng phải lớn hơn 0!")
                continue

        except ValueError:
            print("Lỗi: Vui lòng nhập số hợp lệ!")
            continue

        found = False

        for item in cart_items:

            if item[0] == product_id:

                item[2] = new_quantity

                found = True

                print("Cập nhật số lượng thành công.")

                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    # CHỨC NĂNG 4
    elif choice == "4":

        product_id = input(
            "Nhập mã sản phẩm cần xóa: "
        ).strip().upper()

        found = False

        for item in cart_items:

            if item[0] == product_id:

                cart_items.remove(item)

                found = True

                print("Xóa sản phẩm thành công.")

                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    # CHỨC NĂNG 5
    elif choice == "5":

        print("\nCảm ơn bạn đã sử dụng hệ thống.")
        print("Thoát chương trình...")

        break

    # MENU SAI
    else:

        print(
            "\n[LỖI] Lựa chọn không hợp lệ!"
        )
        print(
            "Vui lòng nhập số từ 1 đến 5."
        )