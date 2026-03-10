#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd

df = pd.read_csv('customer_shopping_behavior.csv')


# In[2]:


df.head()


# In[3]:


df.info()


# In[5]:


df.describe(include='all')


# In[6]:


df.isnull().sum()


# In[7]:


df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))


# In[8]:


df.isnull().sum()


# In[12]:


df.columns = df.columns.str.lower()
df.columns = df. columns. str. replace(' ','_')
df = df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})


# In[10]:


df.columns


# In[14]:


# Create a column age_group
labels = ['Young Adult', 'Adult', 'Middle-aged', 'Senior']
df['age_group']=pd.qcut(df['age'], q=4, labels = labels)


# In[15]:


df[['age','age_group']].head(10)


# In[18]:


# create column purchase_frequency_days

frequency_mapping = {
'Fortnightly': 14,
'Weekly': 7,
'Monthly': 30,
'Quarterly': 90,
'Bi-Weekly': 14,
'Annually': 365,
'Every 3 Months': 90

}

df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)


# In[20]:


df[['purchase_frequency_days','frequency_of_purchases']].head(10)


# In[21]:


df[['discount_applied', 'promo_code_used']].head(10)


# In[22]:


(df['discount_applied']==df['promo_code_used']).all()


# In[23]:


df = df.drop('promo_code_used', axis=1)


# In[24]:


df.columns


# In[25]:


pip install psycopg2-binary sqlalchemy


# In[1]:


import pandas as pd
from sqlalchemy import create_engine

# PostgreSQL details
username = "postgres"
password = "mohit2004"
host = "localhost"
port = "5432"
database = "customer_behavior"

# Create connection
engine = create_engine(f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}")

print("PostgreSQL connected successfully!")


# In[29]:


username = "postgres"
password = "mohit2004"
host = "localhost"
port = "5432"
database = "customer_behavior"

engine = create_engine(f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}")

print("Database connected")


# In[31]:


# Step 2: Load DataFrame into PostgreSQL

table_name = "customer"   # table name in PostgreSQL

df.to_sql(table_name, engine, if_exists="replace", index=False)

print(f"Data successfully loaded into table '{table_name}' in database '{database}'.")


# In[ ]:




