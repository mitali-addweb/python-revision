import pandas as pd

df = pd.DataFrame({
    "Name": ["Mitali", "Deep", "Aarohi", "Arsh"],
    "Age": [21, 22, 24, 23],
    "Sex": ["Female", "Male", "Female", "Male"]
})

print(df)
print(df["Name"])

address = pd.Series(["Ahmedabad", "Bhavnagar", "Baroda", "Surat"], name="Address")
print(address)

print(df["Age"].min())
print(df["Age"].mean())


print(df.describe())

data = [1,2,3]
myvar = pd.Series(data, index = ["x", "y", "z"])

print(myvar)

df = {
    "Name": ["Mitali", "Deep", "Aarohi", "Arsh"],
    "Age": [21, 22, 24, 23],
    "Sex": ["Female", "Male", "Female", "Male"]
}

data2 = pd.DataFrame(df, index = [1,2,3,4])
print(data2)
print(data2.loc[2])