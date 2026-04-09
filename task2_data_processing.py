# Import required libraries
import pandas as pd
import os

# Step 1: Load JSON file
# --------------------------------------

data_folder = "data"

# Find JSON file inside data folder
files = [f for f in os.listdir(data_folder) if f.endswith(".json")]

if not files:
    print("No JSON file found!")
    exit()

# Take latest file
files.sort()
latest_file = files[-1]

file_path = os.path.join(data_folder, latest_file)

# Load JSON into DataFrame
df = pd.read_json(file_path)

print(f"Loaded {len(df)} stories from {file_path}")

# Step 2: Clean the Data
# --------------------------------------

# 1. Remove duplicates based on post_id
df = df.drop_duplicates(subset=["post_id"])
print(f"After removing duplicates: {len(df)}")

# 2. Remove rows with missing important values
df = df.dropna(subset=["post_id", "title", "score"])
print(f"After removing nulls: {len(df)}")

# 3. Fix data types
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)

# 4. Remove low quality data (score < 5)
df = df[df["score"] >= 5]
print(f"After removing low scores: {len(df)}")

# 5. Remove extra spaces from title
df["title"] = df["title"].str.strip()

#Save as CSV
# --------------------------------------

output_file = os.path.join(data_folder, "trends_clean.csv")

df.to_csv(output_file, index=False)

print(f"\nSaved {len(df)} rows to {output_file}")

# Step 4: Summary (stories per category)
print("\nStories per category:")
print(df["category"].value_counts())