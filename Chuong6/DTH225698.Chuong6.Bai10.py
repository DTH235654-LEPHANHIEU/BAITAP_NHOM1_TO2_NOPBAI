from random import randrange
import numpy as np
def TaoMaTran(m,n):
 D=[]
 for i in range(m):
    row=[]
    for j in range(n):
        row.append(randrange(100))
    D.append(row)
 return D
def XuatMaTran(D):
 for row in D:
    for element in row:
        print(element,end='\t')
    print()

def Cong2MaTran(D,Z):
    P = []
    for i in range(len(D)):
        row=[]
        for j in range(len(D[i])):
            row.append(D[i][j]+Z[i][j])
        P.append(row)
    return P
def transpose_matrix(matrix):
    return np.transpose(matrix)
print("Nhập ma trận A: ")
print("Nhập số dòng:")
m1=int(input())
print("Nhập số cột:")
n1=int(input())
D=TaoMaTran(m1,n1)

print("Nhập ma trận B: ")
print("Nhập số dòng:")
m2=int(input())
print("Nhập số cột:")
n2=int(input())
Z=TaoMaTran(m2,n2) 

print("Ma trận A: ")
XuatMaTran(D)
print("\n")
print("Ma trận B: ")
XuatMaTran(Z)
print("\n")
if (m1 != m2) or (n1 != n2):
    print("Không thể cộng 2 ma trận khác dòng hoặc cột!")
else:
    print("2 ma trận sau khi cộng: ")
    XuatMaTran(Cong2MaTran(D,Z))

matrix_a = np.zeros((m1, n1))
matrix_b = np.zeros((m2, n2))
print("Enter elements for matrix A:")
for i in range(m1):
        for j in range(n1):
            matrix_a[i][j] = int(input("Enter element at position   ({i}, {j}): "))

    # Input elements for matrix B
print("Enter elements for matrix B:")
for i in range(m2):
        for j in range(n2):
            matrix_b[i][j] = int(input("Enter element at position   ({i}, {j}): "))
            
transposed_a = transpose_matrix(matrix_a)
transposed_b = transpose_matrix(matrix_b)

print("Transposed Matrix A:")
print(transposed_a)
print("Transposed Matrix B:")
print(transposed_b)

