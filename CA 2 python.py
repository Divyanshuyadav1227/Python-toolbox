import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Load dataset
df = pd.read_csv("C:/Users/ASUS/Downloads/Pollution.csv")
 

# 2. CLEAN DATA

cols = ['pollutant_min', 'pollutant_max', 'pollutant_avg']
  
for col in cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

df = df.dropna(subset=['pollutant_avg', 'pollutant_id', 'state', 'city'])
df = df[(df['state'] != '') & (df['city'] != '') & (df['pollutant_id'] != '')]

# Outliers remove
df = df[df['pollutant_avg'] < df['pollutant_avg'].quantile(0.99)]

sns.set_theme(style="whitegrid")


# 3. Pollutant Type vs Avg

plt.figure()
pollutant_avg = df.groupby('pollutant_id')['pollutant_avg'].mean().sort_values(ascending=False)

sns.barplot(x=pollutant_avg.index, y=pollutant_avg.values, palette='viridis')
plt.title("Average Pollution by Pollutant Type", fontsize=14)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 4. Top 10 States

plt.figure()
state_avg = df.groupby('state')['pollutant_avg'].mean().sort_values(ascending=False).head(10)

sns.barplot(x=state_avg.index, y=state_avg.values, palette='coolwarm')
plt.title("Top 10 Most Polluted States", fontsize=14)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 5. City Distribution

top_cities = df['city'].value_counts().head(8).index
city_data = df[df['city'].isin(top_cities)]

plt.figure(figsize=(10,6))
sns.boxplot(data=city_data, x='city', y='pollutant_avg', palette='Set2')
plt.title("Pollution Distribution in Top Cities", fontsize=14)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 6. Avg vs Max

plt.figure()
sns.scatterplot(
    data=df.sample(min(2000, len(df))),
    x='pollutant_avg',
    y='pollutant_max',
    hue='pollutant_id',
    palette='tab10',
    alpha=0.7
)
plt.title("Average vs Maximum Pollution", fontsize=14)
plt.tight_layout()
plt.show()

# 7. Min vs Max

plt.figure()
sns.scatterplot(
    data=df.sample(min(2000, len(df))),
    x='pollutant_min',
    y='pollutant_max',
    color='orange',
    alpha=0.6
)
plt.title("Minimum vs Maximum Pollution", fontsize=14)
plt.tight_layout()
plt.show()

# 8. Heatmap

plt.figure()
corr = df[['pollutant_min','pollutant_max','pollutant_avg']].corr()

sns.heatmap(corr, annot=True, cmap='Spectral')
plt.title("Correlation Heatmap", fontsize=14)
plt.show()

# 9. Geo Map

geo_df = df.dropna(subset=['latitude','longitude'])

plt.figure(figsize=(8,6))
plt.scatter(
    geo_df['longitude'],
    geo_df['latitude'],
    c=geo_df['pollutant_avg'],
    cmap='plasma',
    alpha=0.6
)
plt.colorbar(label="Pollution Level")
plt.title("Geographical Pollution Distribution", fontsize=14)
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.show()

