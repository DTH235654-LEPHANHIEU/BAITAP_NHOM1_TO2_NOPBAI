def toi_uu_chuoi_danh_tu(chuoi):
  """Hàm tối ưu hóa chuỗi danh từ

  Args:
    chuoi: Chuỗi danh từ cần tối ưu

  Returns:
    Chuỗi danh từ đã được tối ưu
  """

  # Loại bỏ khoảng trắng thừa và tách thành danh sách các từ
  tu_list = chuoi.strip().split()

  # Viết hoa chữ cái đầu tiên của mỗi từ và nối lại thành chuỗi
  chuoi_toi_uu = ' '.join(tu.title() for tu in tu_list)

  return chuoi_toi_uu

# Nhập chuỗi từ người dùng
chuoi = input("Nhập chuỗi danh từ: ")

# Gọi hàm để tối ưu hóa chuỗi và in kết quả
ket_qua = toi_uu_chuoi_danh_tu(chuoi)
print("Chuỗi đã được tối ưu:", ket_qua)