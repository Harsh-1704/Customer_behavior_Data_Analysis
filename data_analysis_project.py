import pandas as pd
from connect_sql import get_engine

engine = get_engine()

df = pd.read_csv('D:\\Downloads\\customer_shopping_behavior.csv')
# print(df.head())

# print(df.info())
# print(df.describe())
# print(df.describe(include = 'all'))

# print(df.isnull().sum())
# df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))
# print(df.isnull().sum())



df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ', '_')
df: pd.DataFrame = df.rename(columns={'purchase_amount_(usd)': 'purchase_amount'})
# print(df.columns)

#create a column age_group
labels = ['youngadults', 'adults','middle-aged', 'seniors']
df['age_group'] = pd.qcut(df['age'], q=4, labels=labels)
# print(df[['age','age_group']].head(10))

# create column purchase_frequency_days
frequency_mapping = {
    'fortnightly': 14,
    'weekly': 7,
    'monthly': 30, 
    'quarterly': 90,
    'Bi-weekly': 14,
    'Annually': 365,
    'Every 3 months': 90,
}

df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)
# print(df[['purchase_frequency_days', 'frequency_of_purchases']].head(10))

# print(df[['discount_applied','promo_code_used']].head(10))
# print((df['discount_applied']==df['promo_code_used']).all())

df = df.drop('promo_code_used',axis=1)
# print(df.columns)

df.to_sql(
    name="customer",
    con=engine,
    schema="dbo",
    if_exists="replace",
    index=False
)

print("Data uploaded successfully!")