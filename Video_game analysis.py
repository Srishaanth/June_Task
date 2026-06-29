import pandas as pd
import numpy as np

# --- TERMINAL DISPLAY SETTINGS ---
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

# 1. Load the dataset
df = pd.read_csv("vgsales.csv")

print("=== VIDEO GAME SALES ANALYSIS ===\n")

# 2. Basic Data Cleaning
df = df.dropna(subset=['Name', 'Global_Sales'])

median_year = np.nanmedian(df['Year'])
df['Year'] = df['Year'].fillna(median_year)

# 3. Summary Statistics
print("=== SUMMARY STATISTICS (SALES IN MILLIONS) ===\n")

print("Global Sales Stats:")
print("  Min Sales    :", round(df["Global_Sales"].min(), 2))
print("  Max Sales    :", round(df["Global_Sales"].max(), 2))
print("  Mean Sales   :", round(df["Global_Sales"].mean(), 2))
print("  Median Sales :", round(df["Global_Sales"].median(), 2))
print()

# 4. Top 5 Highest Selling Games (Globally)
print("--- Top 5 Highest Selling Games Globally ---")
top5 = df[['Name', 'Platform', 'Year', 'Global_Sales']].sort_values(by='Global_Sales', ascending=False).head(5)
print(top5.to_string(index=False))
print()

# 5. Top Game by Region
print("--- #1 Best Selling Game by Region ---")
regions = {
    'North America': 'NA_Sales',
    'Europe': 'EU_Sales',
    'Japan': 'JP_Sales',
    'Other Regions': 'Other_Sales'
}

regional_winners = []
for region_name, column_name in regions.items():
    top_game = df.sort_values(by=column_name, ascending=False).iloc[0]
    regional_winners.append({
        'Region': region_name,
        'Top Game': top_game['Name'],
        'Platform': top_game['Platform'],
        'Sales (Millions)': top_game[column_name]
    })

regional_df = pd.DataFrame(regional_winners)
print(regional_df.to_string(index=False))
print()

# 6. NEW: Top 5 Publishers by Total Global Sales
print("--- Top 5 Publishers by Total Sales ---")
# We group by Publisher, add up all their sales, and sort them highest to lowest
top_publishers = df.groupby('Publisher')['Global_Sales'].sum().reset_index()
top_publishers = top_publishers.sort_values(by='Global_Sales', ascending=False).head(5)
# Round the sales so it looks clean
top_publishers['Global_Sales'] = top_publishers['Global_Sales'].round(1)
print(top_publishers.to_string(index=False))
print()

# 7. NEW: Top 5 Game Genres by Total Global Sales
print("--- Top 5 Game Genres by Total Sales ---")
# We do the exact same logic, but group by Genre instead
top_genres = df.groupby('Genre')['Global_Sales'].sum().reset_index()
top_genres = top_genres.sort_values(by='Global_Sales', ascending=False).head(5)
top_genres['Global_Sales'] = top_genres['Global_Sales'].round(1)
print(top_genres.to_string(index=False))
print()

# 8. NumPy Calculations
sales_array = df['Global_Sales'].dropna().values

print("=== NUMPY CALCULATIONS ===")
print("Standard deviation of sales :", round(np.nanstd(sales_array), 2))
print("Variance of sales           :", round(np.nanvar(sales_array), 2))
print("99th percentile of sales    :", round(np.nanpercentile(sales_array, 99), 2)) 
print("\n=== ANALYSIS COMPLETE ===")