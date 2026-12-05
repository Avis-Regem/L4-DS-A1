#Seaborn lIbrary

import seaborn as sns
import matplotlib.pyplot as plt 

#Part 1- Seaborn load

df = sns.load_dataset('penguins')
df = df.dropna()
print("First 5 rows:")
print(df.head())
print()
print(df.info())
print()
print(df.describe())
print()
print("Species:", df['species'].unique())
print("Islands:", df['island'].unique())

#part 2: histogram
sns.histplot(data=df, x='body_mass_g', bins=20, color='steelblue')
plt.title('Distribution of Penguin Body Mass')
plt.xlabel('Body Mass (grams)')
plt.ylabel('Count')
plt.show()

#Part 3: kde plot

sns.kdeplot(data=df, x='flipper_length_mm', hue='species', fill=True)
plt.title('Flipper Length Shape By Species (KDE)')
plt.xlabel('Flipper Length (mm)')
plt.ylabel('Count')
plt.show()

#Part 4: scatter plot
sns.scatterplot(data=df, x='flipper_length_mm', y='body_mass_g', hue='species')
plt.title('Flipper Length vs Body Mass by species')
plt.xlabel('Flipper Length(mm)')
plt.ylabel('Body Mass(grams)')
plt.show()

#part 5: heatmap
corr = df.corr(numeric_only=True)
print("Correlation table: ")
print(corr)
print()
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap - Penguin Measurements')
plt.show()