import xml.etree.ElementTree as ET
from collections import defaultdict

class DeviceManager:
    def __init__(self, group_file, device_file):
        self.group_file = group_file
        self.device_file = device_file
        self.groups = []  # Danh sách nhóm thiết bị
        self.devices = []  # Danh sách thiết bị

    def load_groups(self):
        """Đọc danh sách nhóm thiết bị từ file XML."""
        try:
            tree = ET.parse(self.group_file)
            root = tree.getroot()
            self.groups = [{"ma": nhom.find("ma").text, "ten": nhom.find("ten").text} for nhom in root.findall("nhom")]
            print("Danh sách nhóm thiết bị đã được tải.")
        except FileNotFoundError:
            print(f"File {self.group_file} không tồn tại.")
        except Exception as e:
            print(f"Lỗi khi đọc file {self.group_file}: {e}")

    def load_devices(self):
        """Đọc danh sách thiết bị từ file XML."""
        try:
            tree = ET.parse(self.device_file)
            root = tree.getroot()
            self.devices = [
                {
                    "ma": thietbi.find("ma").text,
                    "ten": thietbi.find("ten").text,
                    "manhom": thietbi.attrib["manhom"],
                }
                for thietbi in root.findall("thietbi")
            ]
            print("Danh sách thiết bị đã được tải.")
        except FileNotFoundError:
            print(f"File {self.device_file} không tồn tại.")
        except Exception as e:
            print(f"Lỗi khi đọc file {self.device_file}: {e}")

    def display_groups(self):
        """Hiển thị danh sách nhóm thiết bị."""
        print("Danh sách Nhóm Thiết Bị:")
        for group in self.groups:
            print(f"Mã nhóm: {group['ma']}, Tên nhóm: {group['ten']}")

    def display_devices(self):
        """Hiển thị toàn bộ thiết bị."""
        print("Danh sách Thiết Bị:")
        for device in self.devices:
            print(f"Mã: {device['ma']}, Tên: {device['ten']}, Mã nhóm: {device['manhom']}")

    def filter_devices_by_group(self, group_id):
        """Lọc danh sách thiết bị theo mã nhóm."""
        print(f"Danh sách Thiết Bị thuộc nhóm {group_id}:")
        filtered_devices = [device for device in self.devices if device["manhom"] == group_id]
        if filtered_devices:
            for device in filtered_devices:
                print(f"Mã: {device['ma']}, Tên: {device['ten']}")
        else:
            print("Không có thiết bị nào thuộc nhóm này.")

    def group_with_most_devices(self):
        """Tìm nhóm thiết bị có số lượng thiết bị nhiều nhất."""
        group_count = defaultdict(int)
        for device in self.devices:
            group_count[device["manhom"]] += 1

        if group_count:
            max_group = max(group_count, key=group_count.get)
            max_count = group_count[max_group]
            group_name = next((group["ten"] for group in self.groups if group["ma"] == max_group), "Không xác định")
            print(f"Nhóm có nhiều thiết bị nhất: {group_name} (Mã: {max_group}), Số lượng: {max_count}")
        else:
            print("Không có thiết bị nào để phân tích.")

# Sử dụng chương trình
if __name__ == "__main__":
    group_file = "nhomthietbi.xml"
    device_file = "thietbi.xml"

    manager = DeviceManager(group_file, device_file)

    # Load dữ liệu
    manager.load_groups()
    manager.load_devices()

    # Hiển thị danh sách nhóm thiết bị
    print("\n1. Hiển thị danh sách Nhóm Thiết Bị:")
    manager.display_groups()

    # Hiển thị danh sách thiết bị
    print("\n2. Hiển thị danh sách Thiết Bị:")
    manager.display_devices()

    # Lọc thiết bị theo nhóm
    print("\n3. Lọc thiết bị theo Nhóm Thiết Bị (ví dụ: 'n1'):")
    manager.filter_devices_by_group("n1")

    # Xuất nhóm thiết bị có số lượng thiết bị nhiều nhất
    print("\n4. Nhóm có số lượng thiết bị nhiều nhất:")
    manager.group_with_most_devices()
