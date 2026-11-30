import pandas as pd

Data = {
    'Name' : ['Amit','Sagar','Pooja'],
    'Maths' : [85,90,78],
    'Science' : [92,88,80],
    'English' : [75,85,82]
}

df = pd.DataFrame(Data)

df['Total'] = df['Maths'] + df['Science'] + df['English']
print("df before sorting \n")

print(df,"\n")

# print(df.columns)

df_sort = df.sort_values(by='Total' , ascending=False)
print("df after sorting 'Total' in descending order : \n")
print(df_sort)

