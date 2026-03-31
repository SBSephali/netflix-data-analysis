import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/netflix_titles.csv")

df.dropna(subset=['country', 'date_added'], inplace=True)
df['date_added'] = pd.to_datetime(df['date_added'])
df['year_added'] = df['date_added'].dt.year

sns.countplot(x='type', data=df)
plt.title("Movies vs TV Shows")
plt.savefig("visuals/type_distribution.png")
plt.show()
