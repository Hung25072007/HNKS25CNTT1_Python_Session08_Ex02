""" 
    Chức năng 1: Nhập dữ liệu sản phẩm và xem thống kê
    Input: shop_name, product_name, product_description, product_category, keywords
    Output: 
    Tên shop đã chuẩn hóa
    Tên sản phẩm viết hoa chữ cái đầu
    Mô tả sản phẩm
    Độ dài mô tả
    Danh mục viết thường
    Danh sách từ khóa
    Số lượng từ khóa
    Mô tả viết thường
    Mô tả viết hoa
    Chức năng 2: Chuẩn hóa tên shop
    Input: Tên shop
    Output: Tên shop chuẩn hóa
    Chức năng 3: Kiểm tra mã giảm giá
    Input: Mã giảm giá
    Output: Thông báo hợp lệ / không hợp lệ
    Chức năng 4: Tìm kiếm và thay thế từ khóa
    Input: Từ khóa cần tìm, Từ khóa thay thế
    Output: Mô tả sau khi thay thế, Số lần xuất hiện
 """

discount_codes = []
product_description = ""

while True:

    print("\n" + "=" * 60)
    print("     HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE")
    print("=" * 60)

    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")

    print("=" * 60)

    choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    if choice == 1:

        shop_name = input("Nhập tên shop: ").strip()

        if shop_name == "":
            print("Tên shop không được bỏ trống")
            continue

        product_name = input("Nhập tên sản phẩm: ").strip()

        product_description = input(
            "Nhập mô tả sản phẩm: "
        ).strip()

        if product_description == "":
            print("Mô tả sản phẩm không được rỗng")
            continue

        product_category = input(
            "Nhập danh mục sản phẩm: "
        ).strip()

        keywords = input(
            "Nhập danh sách từ khóa: "
        ).strip()

        keyword_list = []

        if keywords != "":
            keyword_items = keywords.split(",")

            for item in keyword_items:
                cleaned_keyword = item.strip()

                if cleaned_keyword != "":
                    keyword_list.append(cleaned_keyword)

        normalized_product_name = product_name.title()

        normalized_category = product_category.lower()

        print("\n========== BÁO CÁO THỐNG KÊ ==========")
        print(f"Tên shop: {shop_name}")
        print(f"Tên sản phẩm: {normalized_product_name}")
        print(f"Mô tả sản phẩm: {product_description}")
        print(f"Độ dài mô tả: {len(product_description)} ký tự")
        print(f"Danh mục sản phẩm: {normalized_category}")
        print(f"Danh sách từ khóa: {keyword_list}")
        print(f"Số lượng từ khóa: {len(keyword_list)}")
        print(f"Mô tả viết thường: {product_description.lower()}")
        print(f"Mô tả viết hoa: {product_description.upper()}")
    elif choice == 2:

        shop_name = input("Nhập tên shop: ").strip()

        if shop_name == "":
            print("Tên shop không được bỏ trống")
            continue

        normalized_shop = shop_name.lower()

        normalized_shop = normalized_shop.replace(
            " ",
            "-"
        )

        if not normalized_shop.startswith("shop-"):
            normalized_shop = "shop-" + normalized_shop

        print(f"Tên shop ban đầu: {shop_name}")

        print(
            f"Tên shop chuẩn hóa: {normalized_shop}"
        )

    elif choice == 3:

        discount_code = input(
            "Nhập mã giảm giá: "
        ).strip()

        if discount_code == "":
            print("Mã giảm giá không được rỗng")

        elif " " in discount_code:
            print("Mã giảm giá không được chứa khoảng trắng")

        elif len(discount_code) < 6 or len(discount_code) > 12:
            print("Mã giảm giá phải từ 6 đến 12 ký tự")

        elif not discount_code.isupper():
            print("Mã giảm giá phải viết hoa toàn bộ")

        elif not discount_code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ cái và số")

        elif not discount_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng SALE")

        else:
            print("Mã giảm giá hợp lệ")

            discount_codes.append(discount_code)

            print(
                f"Danh sách mã giảm giá: {discount_codes}"
            )
    elif choice == 4:

        if product_description == "":
            print(
                "Chưa có mô tả sản phẩm. Hãy nhập ở chức năng 1 trước."
            )
            continue

        find_keyword = input(
            "Nhập từ khóa cần tìm: "
        ).strip()

        replace_keyword = input(
            "Nhập từ khóa thay thế: "
        ).strip()

        keyword_count = product_description.count(
            find_keyword
        )
        if keyword_count > 0:

            new_description = product_description.replace(
                find_keyword,
                replace_keyword
            )

            print(
                f"Số lần xuất hiện của từ khóa: {keyword_count}"
            )

            print("Mô tả sau khi thay thế:")

            print(new_description)
        else:
            print(
                "Không tìm thấy từ khóa trong mô tả sản phẩm"
            )
    elif choice == 5:

        print("Thoát chương trình")
        break