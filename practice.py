import numpy as np
import pandas as pd

# 1. Create a NumPy array
arr = np.array([23, 45, 12, 67, 34, 89, 10])
print("Original array:", arr)
print("Mean:", arr.mean())

# 2. Load it into a Pandas DataFrame
df = pd.DataFrame({"scores": arr})
print("\nDataFrame:")
print(df)

# 3. Filter values greater than the mean
above_mean = df[df["scores"] > arr.mean()]
print("\nScores above mean:")
print(above_mean)

# 4. Save result to CSV
above_mean.to_csv("output.csv", index=False)
print("\nSaved to output.csv!")