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
    check_decision = input("===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====\n"
                           "1. Hiển thị danh sách sản phẩm\n"
                           "2. Thêm sản phẩm mới \n"
                           "3. Cập nhật thông tin sản phẩm \n"
                           "4. Xóa sản phẩm theo mã \n"
                           "5. Thoát chương trình \n"
                           "Lựa chọn(1-5): "
                           )
    if check_decision.isalpha():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    else:
        decision = int(check_decision)
        match decision:
            case 1:
                if len(product_list) >  0:
                    for i in product_list:
                        print(f"Mã SP: {i["product_id"]} | Tên: {i["product_name"]} | Giá: {i["price"]} | Số lượng: {i["quantity"]}")
                else:
                    print("Danh sách sản phẩm hiện đang trống.")
            case 2:
                found = True
                while True: 
                    prod_id = input("Nhập vào mã sản phẩm: ").strip().upper()
                    for i in product_list:
                        if prod_id in i["product_id"]:
                            print("Sản phẩm này đã tồn tại")
                            break
                        else: 
                            found = False
                    if not found:
                        break
                        
                while True:
                    prod_name = input("Nhập vào tên sản phẩm: ").strip().title()
                    if prod_name == "":
                        print("Tên sản phẩm không được trống ")
                    else:
                        break
                while True:
                    prod_price = int(input("Nhập vào giá sản phẩm: "))
                    if prod_price < 0:
                        print("Giá sản phẩm cần là số nguyên dương")
                    else:
                        break
                while True:
                    prod_quant = int(input("Nhập vào số lượng sản phẩm: "))
                    if prod_quant < 0:
                        print("Số lượng sản phẩm cần là số nguyên dương")
                    else:
                        break
                    
                product_list.append({
                    "product_id": prod_id,
                    "product_name": prod_name,
                    "price": prod_price,
                    "quantity": prod_quant
                })
                print("Thêm thành công sản phẩm")
            case 3:
                found = False
                while True:
                    find_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
                    for i in product_list:
                        if find_id in i["product_id"]:
                            found = True
                            while True:
                                prod_name = input("Nhập vào tên sản phẩm: ").strip().title()
                                if prod_name == "":
                                    print("Tên sản phẩm không được trống ")
                                else:
                                    break
                            while True:
                                prod_price = int(input("Nhập vào giá sản phẩm: "))
                                if prod_price < 0:
                                    print("Giá sản phẩm cần là số nguyên dương")
                                else:
                                    break
                            while True:
                                prod_quant = int(input("Nhập vào số lượng sản phẩm: "))
                                if prod_quant < 0:
                                    print("Số lượng sản phẩm cần là số nguyên dương")
                                else:
                                    break
                            product_list[product_list.index(i)] = {
                                    "product_id": i["product_id"],
                                    "product_name": prod_name,
                                    "price": prod_price,
                                    "quantity": prod_quant
                            }
                            break
                    if not found:
                        print("Không tìm thấy mã sản phẩm cần cập nhật!")
                    if found:
                        print("Đã thêm thành công sản phẩm")
                        break
            case 4:
                found = False
                while True:
                    del_id = input("Nhập vào id sản phẩm: ").strip().upper()
                    for i in product_list:
                        if del_id in i["product_id"]:
                            product_list.pop(product_list.index(i))
                            found = True
                    if not found:
                        print("Không tìm thấy mã sản phẩm cần xoá!")
                    if found:
                        print("Đã xóa thành công sản phẩm")
                        break

            case 5:
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

'''
Cách giải quyết những bẫy đề bài đưa ra:
Bẫy 1 — Người dùng nhập mã sản phẩm bị thừa khoảng trắng hoặc viết thường
    Sử dụng strip kèm theo upper ngay sau biến nhập để có thể xóa khoảng trắng thừa và tránh việc viết thường của người dùng
Bẫy 2 — Thêm mã sản phẩm bị trùng
    sử dụng vòng lặp for kêtys hợp với if-else để so sánh mã sản phẩm người dùng nhập vào với giá trị của key mã sản phẩm. Nếu như nhau, 
    thông báo trùng lặp, nếu không, thêm một dòng sản phẩm mới
Bẫy 3 — Cập nhật/Xoá mã sản phẩm không tồn tại
    sử dụng vòng lặp for, cùng với if-else để so sánh mã người dùng nhập với giá trị của key mã sản phẩm. Nếu giống,
    tiến hành xóa/cập nhật theo yêu cầu. Nếu không, thông báo không tồn tại
Bẫy 4 — Nhập giá hoặc số lượng không hợp lệ
    sử dụng if-else để kiểm tra liệu giá và số lượng nhập vào có lớn hơn hoặc bằng 0 không. Nếu đúng thì cho cập nhật/ thêm sản phẩm
    nếu không, thông báo lỗi và cho nhập lại
Bẫy 5 — Nhập sai lựa chọn menu
    sử dụng if-else kết hợp với isalpha để kiểm tra chữ cái. Nếu không phải gán lại kiểu giá trị về int cho biến chọn menu, sử dụng match case
    để kiểm tra những trường hợp không có còn lại 
'''