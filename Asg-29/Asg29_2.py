# Display file content
# Input -> accept file name from user open that file
# output -> Display entire contents on the console

import os

def main():
    try:
        fobj = open("test.txt","r", encoding="utf-8") # UTF-8 stands for Unicode Transformation Format – 8-bit.
                                                      #It is a character encoding format that allows computers to store and read text from almost every language in the world.
                                                    
        print("file is oppend")

        data = fobj.read()
        print("content of file")
        print("=+"*40)
        print(data)

        fobj.close()

    except FileNotFoundError as fobj:
        print("the file is not present in current directory")

if __name__ == "__main__":
    main()