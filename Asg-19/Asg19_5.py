from functools import reduce

def FPrime(n):
    if n <= 1:
        return False

    for i in range(2,n):
        if n % i == 0:
            return False

    return True


GetMulti = lambda x : x * 2 

def RMax(n , i):
    if n > i:
        return n
    else:
        return i


def main():
    n = int(input("enter how many numbers to be stored in the list : "))

    ls = []

    for i in range(n):
        i = int(input("enter the elements : "))
        ls.append(i)

    print("org list : ")
    print(ls)

    Fdata = list(filter(FPrime,ls))
    print("list after filter ",Fdata)

    Mdata = list(map(GetMulti , Fdata))
    print("list after map ",Mdata)

    Rdata = reduce(RMax,Mdata)
    print("max from list",Rdata)

if __name__ == "__main__":
    main()