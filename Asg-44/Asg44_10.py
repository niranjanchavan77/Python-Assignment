import pandas as pd


def main():
    Data = {
            'Name' : ['Amit','Sagar','Pooja'],
            'Maths' : [85,90,78],
            'Science' : [92,88,80],
            'English' : [75,85,82]
        }
    
    df = pd.DataFrame(Data)
    print(df)

    df = df.drop('English' , axis=1)
    print(df)
    
if __name__ =="__main__":
    main()