import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1. LOAD DATA
# -----------------------------
df = pd.read_csv("sample.csv")
df['date'] = pd.to_datetime(df['date'])

# -----------------------------
# 2. BASIC CLEANING
# -----------------------------
df.drop_duplicates(inplace=True)

# -----------------------------
# 3. KPI CALCULATIONS
# -----------------------------
df['engagement_rate'] = (
    df['likes'] + df['comments'] + df['shares']
) / df['views']

df['ctr_percent'] = df['click_through_rate'] * 100

# -----------------------------
# 4. ANALYSIS
# -----------------------------

# Platform performance
platform_perf = df.groupby('platform').agg({
    'views': 'sum',
    'engagement_rate': 'mean'
}).reset_index()

# Author performance
author_perf = df.groupby('author').agg({
    'views': 'sum',
    'engagement_rate': 'mean'
}).reset_index()

# Top 3 stories
top_stories = df.sort_values(
    by='engagement_rate', ascending=False
).head(3)

# -----------------------------
# 5. OUTPUT RESULTS
# -----------------------------
print("\nTop 3 Stories:")
print(top_stories[['story_id', 'platform', 'engagement_rate']])

print("\nPlatform Performance:")
print(platform_perf)

print("\nAuthor Performance:")
print(author_perf)

# Save results
platform_perf.to_csv("platform_perf.csv", index=False)
author_perf.to_csv("author_perf.csv", index=False)

# -----------------------------
# 6. SIMPLE VISUALS
# -----------------------------

# Bar chart - Views per platform
platform_perf.plot(
    x='platform', y='views', kind='bar', title='Views by Platform'
)
plt.tight_layout()
plt.show()

# Line chart - Daily views trend
daily_views = df.groupby('date')['views'].sum()

daily_views.plot(title="Daily Views Trend")
plt.xlabel("Date")
plt.ylabel("Views")
plt.grid()
plt.show()