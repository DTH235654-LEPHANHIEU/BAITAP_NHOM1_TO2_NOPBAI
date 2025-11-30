import os

def lay_ten_file_day_du(duong_dan):
  """Lấy tên file đầy đủ (kèm phần mở rộng) từ một đường dẫn

  Args:
    duong_dan: Đường dẫn đến file

  Returns:
    Tên file đầy đủ
  """

  # Sử dụng hàm basename() từ thư viện os để lấy tên file
  ten_file = os.path.basename(duong_dan)
  return ten_file

def lay_ten_file_khong_mo_rong(duong_dan):
  """Lấy tên file không kèm phần mở rộng từ một đường dẫn

  Args:
    duong_dan: Đường dẫn đến file

  Returns:
    Tên file không kèm phần mở rộng
  """

  # Sử dụng hàm splitext() từ thư viện os để tách tên file và phần mở rộng
  ten_file, mo_rong = os.path.splitext(duong_dan)
  return ten_file

