def count_lines(filename):
    try:
        fobj = open(filename)

        lines = fobj.readlines()

        print("\nContents of the file:")
        for line in lines:
            print(line, end="")

        return len(lines)

        fobj.close()

    except FileNotFoundError as fobj:
        print("file is not present in current directory")

def main():
    file = input("enter the file name : ")

    total_lines = count_lines(file)

    if total_lines > 0:
        print(f"\nNumber of lines in {file}: {total_lines}")

if __name__ == "__main__":
    main()