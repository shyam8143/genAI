import pandas as pd

# marks = pd.Series([85, 92, 78, 90], index=["Math", "Science", "English", "AI"])
# print(marks)

# print(marks["Science"])   # -> 92    (access by label)
# print(marks.mean())       # -> 86.25 (Series have built-in stats too)



# data = {
#     "Name": ["Aarav", "Diya", "Kabir", "Meera"],
#     "Age": [20, 21, 19,12],
#     "Marks": [85, 92, 78, 90],
#     "City": ["Chennai", "Delhi", "Mumbai", "Pune"],
    
# }
# df = pd.DataFrame(data)
# print(df)



df = pd.read_csv("sales.csv")        # load a CSV file into a DataFrame
print(df)

# Other loaders:
# pd.read_excel("data.xlsx")         # Excel files
# pd.read_json("data.json")  
        # JSON files

df.head()        # first 5 rows (df.head(10) for 10)
df.tail()        # last 5 rows
df.shape         # -> (4, 4)   (rows, columns)
df.columns       # -> the column names
df.info()        # column names, data types, and non-null counts
df.describe()    # summary statistics for every numeric column
df.dtypes        # the data type of each column

print(df.describe())
# ->              Age      Marks
#    count   4.000000   4.000000
#    mean   20.500000  86.250000
#    std     1.290994   6.130525
#    min    19.000000  78.000000


# --- Selecting ROWS by position with .iloc ---
df.iloc[0]                 # the first row
df.iloc[0:2]               # the first two rows

# --- Selecting ROWS by label with .loc ---
df.loc[0]                  # row with index label 0
df.loc[0, "Name"]          # a single cell: row 0, column "Name"
