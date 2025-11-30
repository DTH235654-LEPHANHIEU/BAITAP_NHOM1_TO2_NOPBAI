def hinh1(n):
    print("Hinh1: \n")
    for i in range(n-1):
        for j in range(n):
            print(' ',end=' ')
        for k in range(i+1):
            print('*', end=' ')
        print()
    for i in range(1):
        for j in range(2*n):
            print('*',end=' ')
        print()
    for i in range(n-1):
        for j in range(n-1,i,-1):
            print('*',end=' ')
        print()

def hinh2(n):
    print("Hinh2: \n")
    for i in range(n):
        for j in range(n):
            print(' ', end=' ')
        for k in range(i):
            if k == 0 or k == i-1:
               print('*', end=' ')
            else:
                print(' ', end=' ')
        print()
    for i in range(1):
        for j in range(2*n):
            print('*',end=' ')
        print()
    for i in range(n-1):
        for j in range(n,i-1,-1):
            if(j==i+2 or j==n ):             
                print('*',end=' ')
            else:
                print(' ', end=' ')
        print()
def hinh3(n):
    print("Hinh3:")
    for i in range(n):
        if(i==n-1):
            break
        for j in range(n-1):
            print(' ',end=' ')
        for j in range(n,i,-1):
            print('*',end=' ')
        print()
    for i in range(n):
        for j in range(n-i-1):
            print(' ',end=' ')
        for k in range(i+1):
            print('*', end=' ')
        print()

def hinh4(n):
    print("Hinh4:")
    for i in range(n):
        if(i==n-1):
            break
        for j in range(n-1):
            print(' ',end=' ')
        for j in range(n,i,-1):
            if(i==0):
                print('*',end=' ')    
            elif(j==n or j==i+1):
                print('*',end=' ')
            else:
                print(' ',end=' ')
        print()
    for i in range(n):
        for k in range(n,0,-1):
            if(i==n-1):
                print('*',end=' ')
            elif(k==1 or k==i+1):
                print('*', end=' ')
            else:
                print(' ',end=' ')
        print()

n=int(input("Nhap n: "))

import time
hinh1(n)
time.sleep(5)
hinh2(n)
time.sleep(5)
hinh3(n)
time.sleep(5)
hinh4(n)
