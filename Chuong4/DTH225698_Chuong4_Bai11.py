def sum1(n):
   s = 0
   while n > 0:
      s += 1
      n -= 1
   return s
def sum2():
   global val
   s = 0
   while val > 0:
      s += 1
      val -= 1
   return s
def sum3():
   s=0
   for i in range(val, 0, -1):
      s += 1
   return s

#Trường hợp 1
'''def main():
 global val
 val = 5
 print(sum1(5)) 
 print(sum2())  
 print(sum3()) 
main()'''

# sum1 = 5
# sum2 = 5
# sum3 = 0 do trước đó hàm sum2 đã khai báo biến val và val -=1 đến khi val = 0 nên đến sum3 chạy vòng lặp thì không thể chạy tiếp

#Trường hợp 2
'''def main():
 global val
 val = 5
 print(sum1(5))
 print(sum3())
 print(sum2())
main()'''

# sum1 = 5
# sum3 = 5
# sum3 = 5

def main():
   global val
   val = 5
   print(sum2())
   print(sum1(5))
   print(sum3())
main()

# sum1 = 5
# sum2 = 5
# sum3 = 0 do trước đó hàm sum2 đã khai báo biến val và val -=1 đến khi val = 0 nên đến sum3 chạy vòng lặp thì không thể chạy tiếp

