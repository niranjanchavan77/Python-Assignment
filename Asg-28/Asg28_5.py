def main():
    
    file = input("enter the file name : ")

    word = input("enter the word to be search : ")

    try:
        fobj = open(file)

        content = fobj.read()
        

        if word in (content):
            print(f"{word}word is present in {file}")
            
        else:
            print(f"{word}word is not present in {file}")
        
        fobj.close()


    except FileNotFoundError as fobj:
        print("file is not present in current directory")

if __name__ == "__main__":
    main()