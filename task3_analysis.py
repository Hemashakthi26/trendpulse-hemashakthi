# task3_analysis.py
import pandas as pd
import numpy as np
print("Loading cleaned dataset...")

# LOADING AND EXPLORING DATA
file_path = "data/trends_clean.csv"
df = pd.read_csv(file_path)

# Printing first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Printing shape
print("\nDataFrame Shape (rows, columns):")
print(df.shape)

# Average values
avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print("\nAverage score:", avg_score)
print("Average num_comments:", avg_comments)

# BASIC ANALYSIS WITH NUMPY
scores = df["score"].to_numpy()
comments = df["num_comments"].to_numpy()

print("\nScore Statistics : ")
print("Mean:", np.mean(scores))
print("Median:", np.median(scores))
print("Standard Deviation:", np.std(scores))

print("\nHighest score:", np.max(scores))
print("Lowest score:", np.min(scores))

# CATEGORIES WITH MOST STORIES 
most_category = df["category"].value_counts().idxmax()
print("\nCategory with most stories:", most_category)

# STORIES WITH MOST COMMENTS
max_comment_index = np.argmax(comments)
top_comment_story = df.iloc[max_comment_index]

print("\nStory with most comments:")
print("Title:", top_comment_story["title"])
print("Comments:", top_comment_story["num_comments"])

# ADDING NEW COLUMNS
# ENGAGEMENT COLUMN 
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# POPULAR STORY COLUMN 
df["is_popular"] = df["score"] > avg_score

print("\nNew columns added: engagement, is_popular")

# SAVING UPDATED DATA
output_file = "data/trends_analysed.csv"
df.to_csv(output_file, index=False)

print(f"\nSaved analysed data to {output_file}")
print("Task 3 completed successfully")