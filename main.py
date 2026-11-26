import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def create_sample_csv(filename="student_performance.csv"):
    """
    Creates a sample CSV dataset with numerical and categorical attributes
    so the program can run standalone if no external CSV/Excel file is provided.
    """
    sample_data = {
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Department": ["Computer", "IT", "ENTC", "Mechanical", "Civil", "AI&DS"],
        "Study_Hours": [2.5, 3.0, 4.2, 5.0, 5.8, 6.5],
        "Attendance": [72, 76, 82, 88, 91, 95],
        "Avg_Marks": [68, 72, 79, 85, 89, 94],
        "Projects_Completed": [1, 2, 2, 3, 4, 5],
    }
    df_sample = pd.DataFrame(sample_data)
    df_sample.to_csv(filename, index=False)
    print(f"Sample dataset created: '{filename}'\n")


def load_and_inspect_data(file_path):
    """
    Loads a .csv or .xls/.xlsx dataset using Pandas and prints basic inspection details.
    """
    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path)
    elif file_path.endswith((".xls", ".xlsx")):
        df = pd.read_excel(file_path)
    else:
        raise ValueError("Unsupported file format. Please provide a .csv, .xls, or .xlsx file.")

    print("--- 1. Dataset Preview (head) ---")
    print(df.head())

    print("\n--- 2. Dataset Info ---")
    df.info()

    print("\n--- 3. Statistical Summary (describe) ---")
    print(df.describe())

    return df


def visualize_data(df):
    """
    Creates line, bar, scatter plots with Matplotlib and a correlation heatmap with Seaborn.
    """
    # Set overall visual style
    sns.set_theme(style="whitegrid")

    # 1. Line Plot (Trend of Average Marks over Months)
    plt.figure(figsize=(8, 5))
    plt.plot(
        df["Month"],
        df["Avg_Marks"],
        marker="o",
        linestyle="-",
        color="royalblue",
        linewidth=2,
        label="Average Marks",
    )
    plt.title("Line Plot: Monthly Trend of Average Marks", fontsize=13, fontweight="bold")
    plt.xlabel("Month")
    plt.ylabel("Average Marks")
    plt.legend()
    plt.tight_layout()
    plt.show()

    # 2. Bar Plot (Department-wise Comparison of Average Marks)
    plt.figure(figsize=(8, 5))
    plt.bar(
        df["Department"],
        df["Avg_Marks"],
        color="teal",
        edgecolor="black",
        label="Average Marks",
    )
    plt.title("Bar Plot: Department-wise Average Marks", fontsize=13, fontweight="bold")
    plt.xlabel("Department")
    plt.ylabel("Average Marks")
    plt.legend()
    plt.tight_layout()
    plt.show()

    # 3. Scatter Plot (Relationship between Study Hours and Average Marks)
    plt.figure(figsize=(8, 5))
    plt.scatter(
        df["Study_Hours"],
        df["Avg_Marks"],
        color="crimson",
        s=90,
        alpha=0.85,
        label="Student Data",
    )
    plt.title("Scatter Plot: Study Hours vs. Average Marks", fontsize=13, fontweight="bold")
    plt.xlabel("Daily Study Hours")
    plt.ylabel("Average Marks")
    plt.legend()
    plt.tight_layout()
    plt.show()

    # 4. Seaborn Heatmap (Correlation Matrix of Numerical Attributes)
    corr_matrix = df.corr(numeric_only=True)
    print("\n--- 4. Correlation Matrix ---")
    print(corr_matrix)

    plt.figure(figsize=(8, 6))
    sns.heatmap(
        corr_matrix,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        linewidths=0.5,
        vmin=-1,
        vmax=1,
    )
    plt.title("Seaborn Heatmap: Correlation Matrix of Numerical Variables", fontsize=13, fontweight="bold")
    plt.tight_layout()
    plt.show()


# Main program block
if __name__ == "__main__":
    print("--- Data Visualization with Matplotlib and Seaborn ---")

    file_name = input("Enter .csv/.xls filename (press Enter for 'student_performance.csv'): ").strip()
    if not file_name:
        file_name = "student_performance.csv"

    # Generate sample CSV if default file does not exist
    if file_name == "student_performance.csv" and not os.path.exists(file_name):
        create_sample_csv(file_name)

    try:
        dataset = load_and_inspect_data(file_name)
        visualize_data(dataset)
        print("\nSuccess: All plots generated and displayed.")
    except Exception as error:
        print(f"Error: {error}")

# Output:
# --- Data Visualization with Matplotlib and Seaborn ---
# Enter .csv/.xls filename (press Enter for 'student_performance.csv'):
# Sample dataset created: 'student_performance.csv'
#
# --- 1. Dataset Preview (head) ---
#   Month  Department  Study_Hours  Attendance  Avg_Marks  Projects_Completed
# 0   Jan    Computer          2.5          72         68                   1
# 1   Feb          IT          3.0          76         72                   2
# 2   Mar        ENTC          4.2          82         79                   2
# 3   Apr  Mechanical          5.0          88         85                   3
# 4   May       Civil          5.8          91         89                   4
#
# --- 2. Dataset Info ---
# <class 'pandas.core.frame.DataFrame'>
# RangeIndex: 6 entries, 0 to 5
# Data columns (total 6 columns):
#  #   Column              Non-Null Count  Dtype
# ---  ------              --------------  -----
#  0   Month               6 non-null      object
#  1   Department          6 non-null      object
#  2   Study_Hours         6 non-null      float64
#  3   Attendance          6 non-null      int64
#  4   Avg_Marks           6 non-null      int64
#  5   Projects_Completed  6 non-null      int64
# dtypes: float64(1), int64(3), object(2)
# memory usage: 420.0+ bytes
#
# --- 3. Statistical Summary (describe) ---
#        Study_Hours  Attendance  Avg_Marks  Projects_Completed
# count     6.000000    6.000000   6.000000            6.000000
# mean      4.500000   84.000000  81.166667            2.833333
# std       1.531013    8.831761   9.948199            1.471960
# min       2.500000   72.000000  68.000000            1.000000
# 25%       3.300000   77.500000  73.750000            2.000000
# 50%       4.600000   85.000000  82.000000            2.500000
# 75%       5.600000   90.250000  88.000000            3.750000
# max       6.500000   95.000000  94.000000            5.000000
#
# --- 4. Correlation Matrix ---
#                     Study_Hours  Attendance  Avg_Marks  Projects_Completed
# Study_Hours            1.000000    0.996844   0.998591            0.968496
# Attendance             0.996844    1.000000   0.997761            0.955779
# Avg_Marks              0.998591    0.997761   1.000000            0.971008
# Projects_Completed     0.968496    0.955779   0.971008            1.000000
#
# [Displays 4 graphical windows: Line Plot, Bar Plot, Scatter Plot, and Seaborn Heatmap]
#
# Success: All plots generated and displayed.
