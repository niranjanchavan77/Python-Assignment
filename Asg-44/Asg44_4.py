import pandas as pd

Data = {
    'Name' : ['Amit','Sagar','Pooja'],
    'Maths' : [85,90,78],
    'Science' : [92,88,80],
    'English' : [75,85,82]
}

df = pd.DataFrame(Data)

# print(df[df['Science'] > 85])

print(df[df['Science'] > 85] [['Name' , 'Science']])
