import matplotlib.pyplot as plt
import pandas as pd
import numpy as np


def main():
    Data = {
        'Name' : ['Amit','Sagar','Pooja'],
        'Maths' : [85,90,78],
        'Science' : [92,88,80],
        'English' : [75,85,82]
    }

    df = pd.DataFrame(Data)

    bob = df[df["Name"] == 'Amit'][['Maths','Science','English']].values.flatten()
    labels = ["Maths","Science","English"]

    plt.pie(bob,labels=labels, autopct = '%1.1f%%')
    plt.title("bob subject wise distribution")
    plt.show()


if __name__ == "__main__":
    main()