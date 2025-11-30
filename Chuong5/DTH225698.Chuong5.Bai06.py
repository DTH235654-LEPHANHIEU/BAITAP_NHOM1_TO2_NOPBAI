def NegativeNumberInStrings(str):
  """Hàm tìm và in ra các số nguyên âm trong một chuỗi

  Args:
    str: Chuỗi cần kiểm tra

  Returns:
    None
  """

  import re

  # Sử dụng biểu thức chính quy để tìm tất cả các số nguyên âm
  negative_numbers = re.findall(r'-?\d+', str)

  # Lọc ra các số nguyên âm thực sự (không bao gồm số 0)
  negative_numbers = [int(num) for num in negative_numbers if int(num) < 0]

  # In kết quả
  print("Các số nguyên âm trong chuỗi là:", negative_numbers)

# Ví dụ sử dụng hàm
chuoi = input()
NegativeNumberInStrings(chuoi)