import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def main():

    data2 = {
        'Name' : ['Amit','Sagar','Poja'],
        'Math' : [np.nan,76,88],
        'Science' : [91,np.nan,84]
    }

    data2 = pd.DataFrame(data2)

    print("df befor replacing nan values :")
    print(data2)
    print(data2.isnull().sum())

    data2["Math"] = data2["Math"].fillna(data2["Math"].mean())
    data2["Science"] = data2["Science"].fillna(data2["Science"].mean())

    print("df after replacing nan values :")
    print(data2)
    print(data2.isnull().sum())


if __name__ == "__main__":
    main()