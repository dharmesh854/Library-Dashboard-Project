import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


class LibraryDashboard:
    def __init__(self):
        self.data = None

    # ---------- LOAD DATA ----------
    def load_data(self, file_path):
        try:
            self.data = pd.read_csv(file_path)
            self.data["Date"] = pd.to_datetime(self.data["Date"])
            self.data.dropna(inplace=True)
            print("Data loaded successfully!")
        except Exception as e:
            print("Error loading file:", e)

    # ---------- STATISTICS ----------
    def statistics(self):
        
        if self.data is None:
            print("Load data first.")
            return

        avg_days = np.mean(self.data["Borrowing Duration (Days)"])
        most_borrowed = self.data["Book Title"].value_counts().idxmax()
        busiest_day = self.data["Date"].dt.day_name().value_counts().idxmax()

        print("\n--- Statistics ---")
        print("Average Borrowing Days:", round(avg_days, 2))
        print("Most Borrowed Book:", most_borrowed)
        print("Busiest Day:", busiest_day)

    # ---------- FILTER ----------
    def filter_data(self, gen):
        if self.data is None:
            print("Load data first.")
            return

        filter_data = self.data[self.data["Genre"] == gen]
        print("\nFiltered Data:")
        print(filter_data)

    # ---------- REPORT ----------
    def report_generator(self):
        if self.data is None:
            print("Load data first.")
            return

        print("\n--- Report ---")
        print("Total Transactions:", len(self.data))
        print("Total Users:", self.data["User ID"].nunique())

    # ---------- VISUALIZATION ----------
    def bar_chart(self):
        if self.data is None:
            print("Load data first.")
            return

        self.data["Book Title"].value_counts().head(5).plot(kind="bar")
        plt.title("Top 5 Borrowed Books")
        plt.show()

    def line_graph(self):
        if self.data is None:
            print("Load data first.")
            return
        self.data["Month"] = self.data["Date"].dt.month
        self.data.groupby("Month").size().plot()
        plt.title("Monthly Borrowing Trend")
        plt.show()

    def pie_chart(self):
        if self.data is None:
            print("Load data first.")
            return
        self.data["Genre"].value_counts().plot(kind="pie", autopct="%1.1f%%")
        plt.title("Genre Distribution")
        plt.ylabel("")
        plt.show()

    def heatmap(self):
        
        if self.data is None:
            print("Load data first")
            return
        
        self.data["Day"] = self.data["Date"].dt.day_name()
        table = pd.pivot_table(
            self.data,
            values="Borrowing Duration (Days)",
            index="Day",
            aggfunc="mean"
        )
        sns.heatmap(table, annot=True)
        plt.title("Average Borrowing Duration by Day")
        plt.show()


# ---------- MAIN PROGRAM ----------
dashboard = LibraryDashboard()

while True:
    print("\n============================================")
    print("Welcome to the E-Library Dashboard")
    print("============================================")
    print("\n1. Load Data")
    print("2. Show Statistics")
    print("3. Filter by Genre")
    print("4. Generate Report")
    print("5. Show Graphs")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        dashboard.load_data("library_transactions.csv")

    elif choice == "2":
        dashboard.statistics()

    elif choice == "3":
        g = input("Enter Genre (AI,Data Science,Programming,Math): ")
        dashboard.filter_data(g)

    elif choice == "4":
        dashboard.report_generator()

    elif choice == "5":
        while True:
                print("\nDATA VISUALIZATION:")
                print("1. Bar Chart")
                print("2. Line Chart")
                print("3. Pie Chart")
                print("4. Heatmap")
                print("0. Go to Main Menu")
                sbc = int(input("Enter your choice: "))
               
                if sbc == 1:
                    dashboard.bar_chart()
                elif sbc == 2:
                    dashboard.line_graph()
                elif sbc == 3:
                    dashboard.pie_chart()
                elif sbc == 4:
                    dashboard.heatmap()
                elif sbc == 0:
                    print("Going to main menu...")
                    break
                else:
                    print('Invalid Choice !')
                

    elif choice == "0":
        print("\nExiting the program...")
        print("Thank you for visiting the program.")
        print("Goodbye !")
        break

    else:
        print("Invalid choice")
