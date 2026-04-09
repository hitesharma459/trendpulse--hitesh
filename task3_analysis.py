# Import required libraries
import pandas as pd
import numpy as np
# Step 1: Load and Explore Data

# Load CSV file from data folder
file_path = "data/trends_clean.csv"
df = pd.read_csv(file_path)

# Print shape (rows, columns)
print(f"Loaded data: {df.shape}")

# Print first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Calculate average score and comments
avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print(f"\nAverage score   : {avg_score}")
print(f"Average comments: {avg_comments}")

# Step 2: NumPy Analysis

print("\n--- NumPy Stats ---")

# Convert score column to numpy array
scores = df["score"].values

# Mean, Median, Standard Deviation
print(f"Mean score   : {np.mean(scores)}")
print(f"Median score : {np.median(scores)}")
print(f"Std deviation: {np.std(scores)}")

# Max and Min score
print(f"Max score    : {np.max(scores)}")
print(f"Min score    : {np.min(scores)}")

# Category with most stories
category_counts = df["category"].value_counts()
top_category = category_counts.idxmax()
top_count = category_counts.max()

print(f"\nMost stories in: {top_category} ({top_count} stories)")

# Story with most comments
most_commented = df.loc[df["num_comments"].idxmax()]

print(f"\nMost commented story: \"{most_commented['title']}\" — {most_commented['num_comments']} comments")


# Step 3: Add New Columns

# engagement = num_comments / (score + 1)
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# is_popular = score > average score
df["is_popular"] = df["score"] > avg_score

# Step 4: Save Result

output_path = "data/trends_analysed.csv"
df.to_csv(output_path, index=False)

print(f"\nSaved to {output_path}")