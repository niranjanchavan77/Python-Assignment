# Check file exists in current directory
# Input -> accept file name from user open that file
# output -> Check file exists in current directory of not

import os

def main():
    
    file = input("enter the file name : ")

    ret = os.path.exists(file)

    if(ret == True):
        print("file is present in current directory")
    else:
        print("file is not present in current directory")

if __name__ == "__main__":
    main()