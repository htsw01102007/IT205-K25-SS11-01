# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm (Sửa lại index 0)
product_code = product_info[0]

# Lấy tên sản phẩm (Sửa lại index 1)
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm (Dùng hàm len)
product_length = len(product_info)

# Cập nhật giá bán bằng cách tạo Tuple mới
# Lấy 3 phần tử đầu tiên của tuple cũ và ghép với giá trị mới
product_info_updated = (product_info[0], product_info[1], product_info[2], 279000)

# In kết quả
print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info_updated)