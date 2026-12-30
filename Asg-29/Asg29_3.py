# Copy the file Contents into a new file
# input -> accept existing file name from command line arguments
# output -> copy all content from the given file to Demo.txt

import os
import sys

def main():
    try:
        if len(sys.argv) != 2:
            print(" ! invalide input please give proper input !")
            return

        fname = sys.argv[1]

        fobj = open(fname,"r",encoding="utf-8")
        content = fobj.read()

        fobj = open("Demo.txt","w", encoding="utf-8")

        fobj.write(content)

        print(f"Content copied from '{fname}' to Demo.txt successfully!")

        fobj.close()

    except FileNotFoundError as fobj:
            print("the file is not present in current directory")
    
if __name__ =="__main__":
    main()