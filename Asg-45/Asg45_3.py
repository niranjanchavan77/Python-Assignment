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

    df['gender'] = ['F','M','M']

    df_group = (df.groupby('gender')[['Maths','Science','English']].mean())

    print(df_group)

if __name__ == "__main__":
    main()




