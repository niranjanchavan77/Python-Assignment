# Calculate sum of all odd numbers from 1 to n
# using multiprocessing.Pool

import multiprocessing
import os

def CalculateOdd(data):

    SumOdd = 0

    print("process is running with pid : ",os.getpid())

    for i in range(1,data + 1):
        if(i % 2 != 0):
            SumOdd = SumOdd + i

    return SumOdd

def main():

    Result = []

    no = int(input("enter the range of list : "))
    
    lst = []

    for i in range(no):
        i = int(input("enter the numbers : "))
        lst.append(i)

    print("org list : ",lst)

    pobj = multiprocessing.Pool()

    Result = pobj.map(CalculateOdd,lst)

    pobj.close()
    pobj.join()

    print("result is : ",Result)

if __name__ =="__main__":
    main()