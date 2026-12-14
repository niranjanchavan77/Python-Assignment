from functools import reduce

GreaterNum = lambda  x: x >= 70  and x <= 90

Increment = lambda no: no+10

Product = lambda i , no:i * no

def main():

    no = int(input("enter how many elements should store in list : "))

    lst = []

    for i in range (no):
        i = int(input("enter the number : "))
        lst.append(i)

    print("org list ",lst)

    Fdata = list(filter(GreaterNum,lst))
    print("list after filter : ",Fdata)

    Mdata = list(map(Increment,Fdata))
    print("list after mapping : ",Mdata)

    Rdata = reduce(Product,Mdata)
    print("product of list : ",Rdata)


if __name__ == "__main__":
    main()