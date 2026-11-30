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

    df['Total'] = df['Maths'] + df['Science'] + df['English']
    print(df,"\n")

    

    plt.plot(
        df["Name"] == "Amit",
        df[["Maths" , "Science" , "English"]],

        marker = "o",
        linestyle = "--",
        linewidth = 2,
        markersize = 7,          
        label = "student marks"   
    )

    # df.plot(kind="bar", x="Name", y="Total", color="skyblue", legend=False)

    plt.title("Students marks ")
    plt.xlabel("student names")
    plt.ylabel("Total marks")
    plt.grid(True)

    plt.show()

if __name__ == "__main__":
    main()




