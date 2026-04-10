# task4_visualization.py
import pandas as pd
import matplotlib.pyplot as plt
import os

print("Loading analysed dataset...")

# Load CSV
file_path = "data/trends_analysed.csv"
df = pd.read_csv(file_path)

print(f"Loaded {len(df)} stories")

# Creating outputs folder if it doesn't exist
os.makedirs("outputs", exist_ok=True)

# CHART 1: TOP 10 STORIES BY SCORE
# Getting top 10 stories
top10 = df.sort_values(by="score", ascending=False).head(10)

# Shortening long titles
top10["short_title"] = top10["title"].apply(
    lambda x: x[:50] + "..." if len(x) > 50 else x
)

plt.figure(figsize=(8,6))
plt.barh(top10["short_title"], top10["score"])

plt.title("Top 10 Stories by Score")
plt.xlabel("Score")
plt.ylabel("Story Title")

plt.gca().invert_yaxis()

plt.savefig("outputs/chart1_top_stories.png")
plt.close()

print("Saved chart1_top_stories.png")

# CHART 2: STORIES PER CATEGORY
category_counts = df["category"].value_counts()

plt.figure(figsize=(6,5))

colors = ["red", "blue", "green", "orange", "purple"]

plt.bar(category_counts.index, category_counts.values, color=colors)

plt.title("Stories per Category")
plt.xlabel("Category")
plt.ylabel("Number of Stories")

plt.savefig("outputs/chart2_categories.png")
plt.close()

print("Saved chart2_categories.png")

# CHART 3: SCORE VS COMMENTS (SCATTER)

plt.figure(figsize=(6,5))

# Popular stories
popular = df[df["is_popular"] == True]
not_popular = df[df["is_popular"] == False]

plt.scatter(popular["score"], popular["num_comments"], label="Popular")
plt.scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular")

plt.title("Score vs Comments")
plt.xlabel("Score")
plt.ylabel("Number of Comments")
plt.legend()

plt.savefig("outputs/chart3_scatter.png")
plt.close()

print("Saved chart3_scatter.png")

# BONUS — DASHBOARD
fig, axes = plt.subplots(1, 3, figsize=(18,5))

# Chart 1
axes[0].barh(top10["short_title"], top10["score"])
axes[0].set_title("Top 10 Stories")
axes[0].invert_yaxis()

# Chart 2
axes[1].bar(category_counts.index, category_counts.values)
axes[1].set_title("Stories per Category")

# Chart 3
axes[2].scatter(popular["score"], popular["num_comments"], label="Popular")
axes[2].scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular")
axes[2].set_title("Score vs Comments")
axes[2].legend()

fig.suptitle("TrendPulse Dashboard")

plt.tight_layout()
plt.savefig("outputs/dashboard.png")
plt.close()

print("Saved dashboard.png")

print("\nTask 4 completed successfully ")