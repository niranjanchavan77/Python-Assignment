import matplotlib.pyplot as plt
import pandas as pd

def main():
    Data = {
        'Name' : ['Amit','Sagar','Pooja'],
        'Maths' : [85,90,78],
        'Science' : [92,88,80],
        'English' : [75,85,82]
    }

    df = pd.DataFrame(Data)

    df['Maths'].max()

    df["Math_norm"] = (df["Maths"] - df["Maths"].min()) / (df["Maths"].max() - df["Maths"].min())
    print(df[["Name" , "Maths" , "Math_norm"]])

if __name__ == "__main__":
    main()




