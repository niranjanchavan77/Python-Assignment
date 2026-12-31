# Calculate Factorial of multiple numbers simultaneously 
# using multiprocessing.Pool

import multiprocessing
import os

def Factorial(data):

    Fact = 1

    print("process is running with pid : ",os.getpid())

    for i in range(1,data + 1):
        Fact = Fact * i

    return Fact

def main():

    Result = []

    no = int(input("enter the range of list : "))
    
    lst = []

    for i in range(no):
        i = int(input("enter the numbers : "))
        lst.append(i)

    print("org list : ",lst)

    pobj = multiprocessing.Pool()

    Result = pobj.map(Factorial,lst)

    pobj.close()
    pobj.join()

    print("result is : ",Result)

if __name__ =="__main__":
    main()