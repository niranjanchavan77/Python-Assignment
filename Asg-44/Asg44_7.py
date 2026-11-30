import pandas as pd
import matplotlib.pyplot as plt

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

    

    plt.bar(
        df["Name"],
        df["Total"],
        edgecolor="black",
        linewidth = 1,          
        alpha = 0.8,             
        label = "student marks"   
    )

    # df.plot(kind="bar", x="Name", y="Total", color="skyblue", legend=False)

    plt.title("Students marks ")
    plt.xlabel("student names")
    plt.ylabel("Total marks")
    #plt.grid()

    plt.show()

if __name__ == "__main__":
    main()




