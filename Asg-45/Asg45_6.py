import pandas as pd

def main():
    Data = {
            'Name' : ['Amit','Sagar','Pooja'],
            'Maths' : [85,90,78],
            'Science' : [92,88,80],
            'English' : [75,85,82]
        }
    
    df = pd.DataFrame(Data)

    df['Total'] = df[['Maths','Science','English']].sum(axis=1)
    print(df['Total'])

    df['Status'] = df['Total'].apply(lambda x: 'Pass' if x >= 250 else 'Fail')
    print(df[['Name','Total','Status']])

    # number of students pass

    print("Total Passed : ",df[df['Status'] == 'Pass'].shape[0])


if __name__ =="__main__":
    main()