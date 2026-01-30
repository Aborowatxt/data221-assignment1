import pandas as pd

data = {"A": [1, 2, 2, 1],"B": [3.1, 4.2, 1.5, 6.3],"C": [800, 150, 400, 210]}

# Create DataFrame
dataframe = pd.DataFrame(data)

#computed column ( A + B)
dataframe["D"] = dataframe["A"] + dataframe["B"]

print(dataframe)

