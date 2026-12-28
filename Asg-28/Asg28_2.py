def CountWords(filename):
    try: 
        fobj = open(filename)
        content = fobj.read()
        word = content.split()

        fobj.close()

        return len(word)

    except FileNotFoundError as fobj:
            print("file is not present in current directory")


def main():
    file = input("enter the file name : ")

    total_words = CountWords(file)

    print(f"words present in file{file} are {total_words}")

if __name__ == "__main__":
    main()