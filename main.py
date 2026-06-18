from tabulate import tabulate

class Product:
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = self.calculate_revenue()
        self.revenue_type = self.classify_revenue()
        
    def calculate_revenue(self):
        total_revenue = self.price * self.quantity_sold - self.discount
        if total_revenue < 0:
            total_revenue = 0
        return total_revenue

    def classify_revenue(self):
        if self.total_revenue >= 50000000:
            revenue_type = "Cao"
        elif self.total_revenue >= 20000000:
            revenue_type = "Khá"
        elif self.total_revenue >= 5000000:
            revenue_type = "Trung bình"
        else:
            revenue_type = "Thấp"
        return revenue_type

class ProductManager:
    def __init__(self):
        self.products = []
        
    def display_info(self, product_list):
        lst = []
        for i in product_list:
            price_fmt = f"{i.price:,.0f}"
            discount_fmt = f"{i.discount:,.0f}"
            revenue_fmt = f"{i.total_revenue:,.0f}"
            lst.append([i.id, i.name, price_fmt, i.quantity_sold, discount_fmt, revenue_fmt, i.revenue_type])
            
        print("\n" + tabulate(lst, headers=["Mã sản phẩm", "Tên sản phẩm", "Giá bán", "Số lượng đã bán", "Giảm giá", "Tổng doanh thu", "Loại doanh thu"], tablefmt="github"))
    
    def show_all(self):
        print("\n--- DANH SÁCH SẢN PHẨM ---")
        
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return
        
        self.display_info(self.products)

    
    def add_product(self):
        print("\n--- THÊM SẢN PHẨM MỚI ---")
        
        while True:
            id = input("Nhập mã sản phẩm: ").strip().upper()
            if not id:
                print("Mã sản phẩm không được rỗng")
                continue
            
            is_duplicate = False
            for i in self.products:
                if i.id == id:
                    is_duplicate = True
                    break
            if is_duplicate:
                print("Mã sản phẩm đã tồn tại")
                continue
            break
        
        while True:
            name = input("Nhập tên sản phẩm: ").strip()
            if not name:
                print("Tên sản phẩm không được rỗng")
                continue
            break

        while True:
            try:
                price = float(input("Nhập giá bán: "))
                if price < 0:
                    print("Giá bán phải lớn hơn hoặc bằng 0")
                    continue
                break
            except ValueError:
                print("Giá bán phải là một số")
                
        while True:
            try:
                quantity_sold = int(input("Nhập số lượng đã bán: "))
                if quantity_sold < 0 or quantity_sold > 10000:
                    print("Số lượng đã bán phải từ 0 đến 10,000")
                    continue
                break
            except ValueError:
                print("Số lượng đã bán phải là một số nguyên")
                
        while True:
            try:
                discount = float(input("Nhập giá giảm: "))
                if discount < 0:
                    print("Giá giảm phải lớn hơn hoặc bằng 0")
                    continue
                break
            except ValueError:
                print("Giá giảm phải là một số")
                
        new_product = Product(id, name, price, quantity_sold, discount)
        self.products.append(new_product)
        print("\nThêm sản phẩm thành công!")

    def update_product(self):
        print("\n--- CẬP NHẬT SẢN PHẨM ---")
        
        id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        found = False
        for i in self.products:
            if i.id == id:
                found = True
                print(f"Đang cập nhật cho sản phẩm: {i.name}")
                
                while True:
                    try:
                        price = float(input("Nhập giá bán: "))
                        if price < 0:
                            print("Giá bán phải lớn hơn hoặc bằng 0")
                            continue
                        break
                    except ValueError:
                        print("Giá bán phải là một số")
                        
                while True:
                    try:
                        quantity_sold = int(input("Nhập số lượng đã bán: "))
                        if quantity_sold < 0 or quantity_sold > 10000:
                            print("Số lượng đã bán phải từ 0 đến 10,000")
                            continue
                        break
                    except ValueError:
                        print("Số lượng đã bán phải là một số nguyên")
                        
                while True:
                    try:
                        discount = float(input("Nhập giá giảm: "))
                        if discount < 0:
                            print("Giá giảm phải lớn hơn hoặc bằng 0")
                            continue
                        break
                    except ValueError:
                        print("Giá giảm phải là một số")
                        
                i.price = price
                i.quantity_sold = quantity_sold
                i.discount = discount
                i.total_revenue = i.calculate_revenue()
                i.revenue_type = i.classify_revenue()
                
                print("\nCập nhật sản phẩm thành công!")
                break
            
        if not found:
            print("Không tìm thấy sản phẩm cần cập nhật!")
    
    def delete_product(self):
        print("\n--- XÓA SẢN PHẨM ---")
        
        id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        found = False
        
        for i in self.products:
            if i.id == id:
                found = True
                while True:
                    confirm = input(f"Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ").strip().upper()
                    
                    if confirm == 'Y':
                        self.products.remove(i)
                        print("\nXóa sản phẩm thành công!")
                        break
                    elif confirm == 'N':
                        print("\nĐã hủy thao tác xóa!")
                        break
                    else:
                        print("Lựa chọn không hợp lệ")
                        continue
                break

        if not found:
            print("Không tìm thấy sản phẩm cần xóa!")
    
    def search_product(self):
        print("\n--- TÌM KIẾM SẢN PHẨM ---")
        keyword = input("Nhập từ khóa tìm kiếm: ").strip().lower()
        
        matched_products = []

        for i in self.products:
            if keyword in i.name.lower():
                matched_products.append(i)
                
        if not matched_products:
            print("Không tìm thấy sản phẩm phù hợp!")
            return

        print("Kết quả tìm kiếm:")
        self.display_info(matched_products)

    def statistics(self):
        print("\n--- THỐNG KÊ DOANH THU ---")
        if not self.products:
            print("Chưa có dữ liệu để thống kê!")
            return
        
        low_count = 0
        medium_count = 0
        fair_count = 0
        high_count = 0
        
        for i in self.products:
            if i.revenue_type == "Thấp":
                low_count += 1
            elif i.revenue_type == "Trung bình":
                medium_count += 1
            elif i.revenue_type == "Khá":
                fair_count += 1
            elif i.revenue_type == "Cao":
                high_count += 1
                
        data = [
            ["Thấp", low_count],
            ["Trung bình", medium_count],
            ["Khá", fair_count],
            ["Cao", high_count]
        ]
        
        print(tabulate(data, headers=["Phân loại doanh thu", "Số lượng sản phẩm"], tablefmt="github"))

products_list = [
        Product("SP001", "Laptop Dell", 15000000, 3, 2000000),
        Product("SP002", "Chuột Logitech", 350000, 20, 500000),
        Product("SP003", "Bàn phím cơ AKKO", 1200000, 10, 1000000),
        Product("SP004", "Màn hình Samsung", 4500000, 5, 0),
        Product("SP005", "Tai nghe Sony", 2500000, 1, 0)
    ]

product_manager = ProductManager()
product_manager.products = products_list

def display_menu():
    print("\n================ MENU ================")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật sản phẩm")
    print("4. Xóa sản phẩm")
    print("5. Tìm kiếm sản phẩm")
    print("6. Thống kê doanh thu")
    print("7. Thoát")
    print("=====================================")

def main():
    while True:
        display_menu()

        choice = input("Nhập lựa chọn của bạn:")
        
        if choice == "1":
            product_manager.show_all()
            
        elif choice == "2":
            product_manager.add_product()
            
        elif choice == "3":
            product_manager.update_product()
            
        elif choice == "4":
            product_manager.delete_product()

        elif choice == "5":
            product_manager.search_product()
            
        elif choice == "6":
            product_manager.statistics()
            
        elif choice == "7":
            print("Cảm ơn bạn đã sử dụng dịch vụ!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
            
if __name__ == "__main__":
    main()