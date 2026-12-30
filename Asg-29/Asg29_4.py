# Compare Two Files (Command Line)
# input -> Two file names through command line arguments 
# output -> compaire the contents of both files
# if both file contains same contents display Success
# otherwise display failure 

import os
import sys

def main():
    try:
        if len(sys.argv) != 3:
            print(" ! invalide input please give proper input !")
            return

        f1name = sys.argv[1]
        f2name = sys.argv[2]

        fobj1 = open(f1name,"r",encoding="utf-8")
        fobj2 = open(f2name,"r",encoding="utf-8")

        data1 = fobj1.read()
        data2 = fobj2.read()

        if data1 == data2:
             print("Success: Both files contain the same data")
        else:
             print("Failure: Both files contain the different data")

        fobj1.close()
        fobj2.close()

    except FileNotFoundError as fobj:
            print("the file is not present in current directory")
    
if __name__ =="__main__":
    main()