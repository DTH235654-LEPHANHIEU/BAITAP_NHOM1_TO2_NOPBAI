class Product:
    def __init__(self, product_id, name, price, category_id):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.category_id = category_id

    def __str__(self):
        return f"{self.product_id},{self.name},{self.price},{self.category_id}"

class Category:
    def __init__(self, category_id, name):
        self.category_id = category_id
        self.name = name
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product_id):
        self.products = [p for p in self.products if p.product_id != product_id]

    def find_product(self, product_id):
        for p in self.products:
            if p.product_id == product_id:
                return p
        return None

    def __str__(self):
        return f"{self.category_id},{self.name}"

def save_to_file(categories, filename="data.txt"):
    with open(filename, "w") as file:
        for category in categories:
            file.write(str(category) + ":\n")
            for product in category.products:
                file.write("\t"+str(product) + "\n")

def load_from_file(filename="data.txt"):
    categories = []
    try:
        with open(filename, "r") as file:
            lines = file.readlines()
            current_category = None
            for line in lines:
                line = line.strip()
                if line:
                    parts = line.split(",")
                    if len(parts) == 2:  # Category line
                        category_id, category_name = parts
                        current_category = Category(category_id, category_name)
                        categories.append(current_category)
                    elif len(parts) == 4:  # Product line
                        product_id, product_name, product_price, category_id = parts
                        product = Product(product_id, product_name, float(product_price), category_id)
                        current_category.add_product(product)
    except FileNotFoundError:
        print("File not found. Starting with empty data.")
    return categories
def add_product_to_category(categories, category_id, product):
    category = next((cat for cat in categories if cat.category_id == category_id), None)
    if category:
        category.add_product(product)
    else:
        print(f"Category with ID {category_id} not found.")

def remove_product_from_category(categories, category_id, product_id):
    category = next((cat for cat in categories if cat.category_id == category_id), None)
    if category:
        category.remove_product(product_id)
    else:
        print(f"Category with ID {category_id} not found.")

def search_product_by_id(categories, product_id):
    for category in categories:
        product = category.find_product(product_id)
        if product:
            return product
    return None

def sort_products(categories, by_price=False):
    for category in categories:
        category.products.sort(key=lambda x: x.price if by_price else x.name)

def edit_product(categories, product_id, new_name=None, new_price=None):
    for category in categories:
        product = category.find_product(product_id)
        if product:
            if new_name:
                product.name = new_name
            if new_price is not None:
                product.price = new_price
            return
    print(f"Product with ID {product_id} not found.")
def main():
    categories = load_from_file()
    
    while True:
        print("\n--- Quản lý sản phẩm ---")
        print("1. Thêm danh mục")
        print("2. Thêm sản phẩm")
        print("3. Sửa sản phẩm")
        print("4. Xóa sản phẩm")
        print("5. Tìm kiếm sản phẩm")
        print("6. Sắp xếp sản phẩm")
        print("7. Lưu và thoát")
        
        choice = input("Chọn chức năng: ")

        if choice == "1":
            category_id = input("Nhập mã danh mục: ")
            category_name = input("Nhập tên danh mục: ")
            categories.append(Category(category_id, category_name))
        elif choice == "2":
            category_id = input("Nhập mã danh mục: ")
            product_id = input("Nhập mã sản phẩm: ")
            product_name = input("Nhập tên sản phẩm: ")
            price = float(input("Nhập đơn giá sản phẩm: "))
            product = Product(product_id, product_name, price, category_id)
            add_product_to_category(categories, category_id, product)
        elif choice == "3":
            product_id = input("Nhập mã sản phẩm cần sửa: ")
            new_name = input("Nhập tên mới (nếu cần): ")
            new_price = input("Nhập giá mới (nếu cần): ")
            new_price = float(new_price) if new_price else None
            edit_product(categories, product_id, new_name, new_price)
        elif choice == "4":
            product_id = input("Nhập mã sản phẩm cần xóa: ")
            category_id = input("Nhập mã danh mục chứa sản phẩm: ")
            remove_product_from_category(categories, category_id, product_id)
        elif choice == "5":
            product_id = input("Nhập mã sản phẩm cần tìm: ")
            product = search_product_by_id(categories, product_id)
            if product:
                print(f"Sản phẩm tìm thấy: {product}")
            else:
                print("Sản phẩm không tồn tại.")
        elif choice == "6":
            sort_by = input("Sắp xếp theo giá (gõ 'price') hoặc tên (gõ 'name'): ")
            sort_products(categories, by_price=(sort_by == 'price'))
            print("Đã sắp xếp sản phẩm.")
        elif choice == "7":
            save_to_file(categories)
            print("Dữ liệu đã được lưu.")
            break
        else:
            print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()
