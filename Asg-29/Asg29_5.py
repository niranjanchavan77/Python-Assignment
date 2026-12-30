# Frequency of a String in File
# input -> File name and one String from user
# output -> Frequency (count of occurrences) of that string in the file

import os

def Frequency(filename,Str):

    if(os.path.exists(filename)):
        print("file is present in the current directory")

        fobj = open(filename)
        content = fobj.read()
    
        if( Str in content):
            Count = content.count(Str)
            print("Frequency of string is:", Count)
        else:
            print("String not present in the file ")
    
        fobj.close()

    else:
        print("file is not present in the current directory")
        
def main():

    file = input("enter the name of file : ")
    word = input("enter the String to count occurrences: ")

    Frequency(file,word)
if __name__ =="__main__":
    main()