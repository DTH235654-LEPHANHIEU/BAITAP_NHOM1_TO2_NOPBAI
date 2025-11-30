import json

class Student:
    def __init__(self, student_id, name, birth_year, class_id):
        self.student_id = student_id
        self.name = name
        self.birth_year = birth_year
        self.class_id = class_id

    def __str__(self):
        return f"{self.student_id}, {self.name}, {self.birth_year}, {self.class_id}"

    def to_dict(self):
        return {
            'student_id': self.student_id,
            'name': self.name,
            'birth_year': self.birth_year,
            'class_id': self.class_id
        }

class Classroom:
    def __init__(self, class_id, class_name):
        self.class_id = class_id
        self.class_name = class_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, student_id):
        self.students = [s for s in self.students if s.student_id != student_id]

    def find_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                return s
        return None

    def to_dict(self):
        return {
            'class_id': self.class_id,
            'class_name': self.class_name,
            'students': [student.to_dict() for student in self.students]
        }

def add_student_to_class(classes, class_id, student):
    classroom = next((cls for cls in classes if cls.class_id == class_id), None)
    if classroom:
        classroom.add_student(student)
    else:
        print(f"Class with ID {class_id} not found.")

def remove_student_from_class(classes, class_id, student_id):
    classroom = next((cls for cls in classes if cls.class_id == class_id), None)
    if classroom:
        classroom.remove_student(student_id)
    else:
        print(f"Class with ID {class_id} not found.")

def search_student_by_id(classes, student_id):
    for classroom in classes:
        student = classroom.find_student(student_id)
        if student:
            return student
    return None

def edit_student(classes, student_id, new_name=None, new_birth_year=None):
    for classroom in classes:
        student = classroom.find_student(student_id)
        if student:
            if new_name:
                student.name = new_name
            if new_birth_year:
                student.birth_year = new_birth_year
            return
    print(f"Student with ID {student_id} not found.")

def sort_students(classes, by_name=True):
    for classroom in classes:
        classroom.students.sort(key=lambda s: s.name if by_name else s.birth_year)
def save_to_file(classes, filename="data.json"):
    data = [classroom.to_dict() for classroom in classes]
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

def load_from_file(filename="data.json"):
    classes = []
    try:
        with open(filename, "r") as file:
            data = json.load(file)
            for class_data in data:
                classroom = Classroom(class_data['class_id'], class_data['class_name'])
                for student_data in class_data['students']:
                    student = Student(student_data['student_id'], student_data['name'], student_data['birth_year'], student_data['class_id'])
                    classroom.add_student(student)
                classes.append(classroom)
    except FileNotFoundError:
        print("File not found. Starting with empty data.")
    return classes
def main():
    classes = load_from_file()

    while True:
        print("\n--- Quản lý Sinh Viên ---")
        print("1. Thêm lớp học")
        print("2. Thêm sinh viên")
        print("3. Sửa thông tin sinh viên")
        print("4. Xóa sinh viên")
        print("5. Tìm kiếm sinh viên")
        print("6. Sắp xếp sinh viên")
        print("7. Lưu và thoát")

        choice = input("Chọn chức năng: ")

        if choice == "1":
            class_id = input("Nhập mã lớp học: ")
            class_name = input("Nhập tên lớp học: ")
            classes.append(Classroom(class_id, class_name))
        elif choice == "2":
            class_id = input("Nhập mã lớp học: ")
            student_id = input("Nhập mã sinh viên: ")
            name = input("Nhập tên sinh viên: ")
            birth_year = int(input("Nhập năm sinh: "))
            student = Student(student_id, name, birth_year, class_id)
            add_student_to_class(classes, class_id, student)
        elif choice == "3":
            student_id = input("Nhập mã sinh viên cần sửa: ")
            new_name = input("Nhập tên mới (nếu cần): ")
            new_birth_year = input("Nhập năm sinh mới (nếu cần): ")
            new_birth_year = int(new_birth_year) if new_birth_year else None
            edit_student(classes, student_id, new_name, new_birth_year)
        elif choice == "4":
            student_id = input("Nhập mã sinh viên cần xóa: ")
            class_id = input("Nhập mã lớp học chứa sinh viên: ")
            remove_student_from_class(classes, class_id, student_id)
        elif choice == "5":
            student_id = input("Nhập mã sinh viên cần tìm: ")
            student = search_student_by_id(classes, student_id)
            if student:
                print(f"Sinh viên tìm thấy: {student}")
            else:
                print("Sinh viên không tồn tại.")
        elif choice == "6":
            sort_by = input("Sắp xếp theo tên (gõ 'name') hoặc năm sinh (gõ 'birth_year'): ")
            sort_students(classes, by_name=(sort_by == 'name'))
            print("Đã sắp xếp sinh viên.")
        elif choice == "7":
            save_to_file(classes)
            print("Dữ liệu đã được lưu.")
            break
        else:
            print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()

