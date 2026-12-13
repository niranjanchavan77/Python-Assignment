import matplotlib.pyplot as plt
import pandas as pd

from sklearn.preprocessing import OneHotEncoder


def main():
    Data = {
        'Name' : ['Amit','Sagar','Pooja'],
        'Maths' : [85,90,78],
        'Science' : [92,88,80],
        'English' : [75,85,82]
    }

    df = pd.DataFrame(Data)

    df['gender'] = ['F','M','M']

    df_encode = pd.get_dummies(df, columns=['gender'] , dtype= int)
    print(df_encode)


if __name__ == "__main__":
    main()




