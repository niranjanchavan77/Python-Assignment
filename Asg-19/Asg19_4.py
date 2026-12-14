from functools import reduce

GetEven = lambda n : n % 2 == 0

GetSquare = lambda x : x * x    # x ** 2

GetAdd = lambda i , n : i + n

def main():
    n = int(input("enter how many numbers to be stored in the list : "))

    ls = []

    for i in range(n):
        i = int(input("enter the elements : "))
        ls.append(i)

    print("org list : ")
    print(ls)

    Fdata = list(filter(GetEven,ls))
    print("list after filter ",Fdata)

    Mdata = list(map(GetSquare , Fdata))
    print("list after map ",Mdata)

    Rdata = reduce(GetAdd , Mdata)
    print("list after reduce ",Rdata)

if __name__ == "__main__":
    main()