# Calculate the sum of all even numbers from 1 to n for evry number from the given list
# using multiprocessing.Pool

import multiprocessing
import os

def SummationEven(data):

    SumEven = 0

    print("process is running with pid : ",os.getpid())

    for i in range(2,data + 1):
        SumEven = SumEven + i

    return SumEven

def main():

    Result = []

    no = int(input("enter the range of list : "))
    
    lst = []

    for i in range(no):
        i = int(input("enter the numbers : "))
        lst.append(i)

    print("org list : ",lst)

    pobj = multiprocessing.Pool()

    Result = pobj.map(SummationEven,lst)

    pobj.close()
    pobj.join()

    print("result is : ",Result)

if __name__ =="__main__":
    main()