# task2_data_processing.py
import pandas as pd
import glob
print("Loading JSON data...")
# LOADING JSON FILE
files = glob.glob("data/trends_*.json")
if not files:
    print("No JSON file found! Run Task 1 first.")
    exit()
json_file = max(files)
# load JSON into DataFrame
df = pd.read_json(json_file)
print(f"Loaded {len(df)} stories from {json_file}")

# CLEANING THE DATA
# Removing duplicate stories based on post_id
df = df.drop_duplicates(subset="post_id")
print(f"After removing duplicates: {len(df)}")

# Removing rows with missing important values
df = df.dropna(subset=["post_id", "title", "score"])
print(f"After removing nulls: {len(df)}")

# Converting data types
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].fillna(0).astype(int)

# Removing low-quality stories 
df = df[df["score"] >= 5]
print(f"After removing low scores: {len(df)}")

# Removing extra whitespace in title
df["title"] = df["title"].str.strip()

# SAVING CLEAN DATA AS CSV
output_file = "data/trends_clean.csv"
df.to_csv(output_file, index=False)

print(f"\nSaved {len(df)} rows to {output_file}")

print("\nStories per category:")
print(df["category"].value_counts())