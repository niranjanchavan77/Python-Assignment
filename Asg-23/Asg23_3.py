# Count how many even numbers exist between 1 to n using Pool.map()
# using multiprocessing.Pool

import multiprocessing
import os

def CalculateEven(data):

    CountEven = 0

    print("process is running with pid : ",os.getpid())

    for i in range(2,data + 1):
        if(i % 2 == 0):
            CountEven = CountEven + 1

    return CountEven

def main():

    Result = []

    no = int(input("enter the range of list : "))
    
    lst = []

    for i in range(no):
        i = int(input("enter the numbers : "))
        lst.append(i)

    print("org list : ",lst)

    pobj = multiprocessing.Pool()

    Result = pobj.map(CalculateEven,lst)

    pobj.close()
    pobj.join()

    print("result is : ",Result)

if __name__ =="__main__":
    main()