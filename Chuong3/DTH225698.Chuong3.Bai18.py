
def hinh1(n):
    print("Hinh1: \n")
    for i in range(n):
        print("*", end="")
    print()
    for i in range(n-2):
        print("*", end="")
        for j in range(n-2):
            print(" ", end="")
        print("*")
    for i in range(n):
        print("*", end="")
    print()

def hinh2(n):
    print("Hinh2: \n")
    for i in range(n):
        for j in range(n-i-1):
            print(' ',end='')
        for k in range(i+1):
            print('*', end='')
        print()

def hinh3(n):
    print("Hinh3: \n")
    for i in range(1,n):
        for j in range(i):
            if j == 0 or j == i-1:
               print("*", end="")
            else:
                print(" ", end="")
        print()
    for i in range(1):
        for j in range(2*n-1):
            print('*',end='')
        print()
    for i in range(n,2*n):
        for j in range(i):
            print(" ", end="")
        for k in range(2*n-i-1):
            if(k==2*n-i-2 or k==0):
                print("*", end="")
            else:
                print(" ",end="")
        print()


#hinh1(n)
#hinh2(n)
hinh3(5)


