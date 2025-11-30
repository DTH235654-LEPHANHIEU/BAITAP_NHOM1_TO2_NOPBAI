import openpyxl

class Employee:
    def __init__(self, stt, ma, ten, tuoi):
        self.stt=stt
        self.ma = ma
        self.ten = ten
        self.tuoi = tuoi

    def __str__(self):
        return f"STT: {self.stt}, Mã: {self.ma}, Tên: {self.ten}, Tuổi: {self.tuoi}"

class EmployeeManager:
    def __init__(self):
        self.employees = []

    def add_employee(self, stt, ma, ten, tuoi):
        employee = Employee(stt, ma, ten, tuoi)
        self.employees.append(employee)
        print(f"Đã thêm nhân viên {ten}.")

    def save_to_excel(self, fileten):
        workbook = openpyxl.Workbook()
        sheet = workbook.active
        sheet.title = "NhanVien"
        # Header
        sheet.append(["STT","Mã", "Tên", "Tuổi"])
        # Data
        for emp in self.employees:
            sheet.append([emp.stt, emp.ma, emp.ten, emp.tuoi])
        workbook.save(fileten)
        print(f"Data saved to {fileten}.")

    def load_from_excel(self, fileten):
        try:
            workbook = openpyxl.load_workbook(fileten)
            sheet = workbook["NhanVien"]
            self.employees = []
            for row in sheet.iter_rows(min_row=2, values_only=True):
                stt, ma, ten, tuoi = row
                self.employees.append(Employee(stt, ma, ten, tuoi))
            print(f"Data loaded from {fileten}.")
        except FileNotFoundError:
            print("File not found.")
        except Exception as e:
            print(f"Error loading file: {e}")

    def sort_by_tuoi(self):
        self.employees.sort(key=lambda emp: emp.tuoi)
        print("Employees sorted by tuoi in ascending order.")

    def display_employees(self):
        if not self.employees:
            print("No employees to display.")
        else:
            for emp in self.employees:
                print(emp)

# Example usage
if __name__ == "__main__":
    manager = EmployeeManager()

    # Add employees
    manager.add_employee("1","NV1", "An", 18)
    manager.add_employee("2","NV2", "Lành", 22)
    manager.add_employee("3","NV3", "Giải", 20)
    manager.add_employee("4","NV4", "Thoát", 19)
    manager.add_employee("5","NV5", "Hạnh", 25)
    manager.add_employee("6","NV6", "Phúc", 24)

    # Display employees
    print("Employee List:")
    manager.display_employees()

    # Save to Excel
    manager.save_to_excel("NhanVien.xlsx")

    # Load from Excel
    manager.load_from_excel("NhanVien.xlsx")
    print("\nLoaded Employee List:")
    manager.display_employees()

    # Sort employees by age
    manager.sort_by_tuoi()
    print("\nSorted Employee List by tuoi:")
    manager.display_employees()

    # Save sorted list back to Excel
    manager.save_to_excel("SapXepTheoTuoi.xlsx")
