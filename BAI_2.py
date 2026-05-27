# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách  
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.pop(3)

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)

#nếu muốn lấy đơn hàng đầu ta phải ghi pop(0) để lấy phần tử đầu , nếu không khi vào 
#sẽ tự động x

#khi nhập thêm hàng hỏa tốc ge100-fast ,
#đơn hàng 101 sang vị trí số 1 và 102 sang vị trí số 2
