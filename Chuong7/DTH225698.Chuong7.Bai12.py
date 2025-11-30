import csv
import random

def create_csv_file(filename):
    """Tạo file CSV với 10 dòng, mỗi dòng chứa 10 số ngẫu nhiên."""
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        for _ in range(10):
            # Tạo một dòng gồm 10 số ngẫu nhiên từ 1 đến 100
            row = [random.randint(1, 100) for _ in range(10)]
            writer.writerow(row)
    print(f"File '{filename}' đã được tạo thành công.")

def read_csv_and_sum(filename):
    """Đọc file CSV và tính tổng giá trị trên mỗi dòng."""
    try:
        with open(filename, mode='r') as file:
            reader = csv.reader(file)
            print("Tổng các giá trị trên mỗi dòng:")
            for i, row in enumerate(reader, start=1):
                # Chuyển đổi các phần tử của dòng từ chuỗi sang số nguyên
                numbers = list(map(int, row))
                total = sum(numbers)
                print(f"Dòng {i}: Tổng = {total}")
    except FileNotFoundError:
        print(f"File '{filename}' không tồn tại.")

# Sử dụng chương trình
if __name__ == "__main__":
    filename = "numbers.csv"

    # Bước 1: Tạo file CSV
    create_csv_file(filename)

    # Bước 2: Đọc file CSV và tính tổng
    read_csv_and_sum(filename)