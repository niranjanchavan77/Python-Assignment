import pandas as pd
import matplotlib.pyplot as plt


def main():
    Data = {
            'Name' : ['Amit','Sagar','Pooja'],
            'Maths' : [85,90,78],
            'Science' : [92,88,80],
            'English' : [75,85,82]
        }
    
    df = pd.DataFrame(Data)

    plt.hist(df["Maths"],bins=8,edgecolor="black")
    plt.title("Maths")
    plt.xlabel("Marks")
    plt.ylabel("frequancy")
    plt.show()


if __name__ == "__main__":
    main()