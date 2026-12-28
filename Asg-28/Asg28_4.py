import os

def CopyFile(filename,copyfile):

    if(os.path.exists(filename)):
        print("file is present")
    else:
        print("file does not exists")

    fobj = open(filename)
    content = fobj.read()

    fobj = open(copyfile,"w")
    print("file gets oppend")

    fobj.write(content)
    
    print(f"Content copied from '{filename}' to '{copyfile}' successfully!")

    fobj.close()


def main():

    file = input("enter the name of source file  : ")
    copied = input("enter the name of copied file : ")

    CopyFile(file,copied)

if __name__ =="__main__":
    main()