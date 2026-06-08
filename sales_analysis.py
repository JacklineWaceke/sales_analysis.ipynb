#!/usr/bin/env python
# coding: utf-8

# In[51]:


import pandas as pd
import matplotlib.pyplot as plt


# In[52]:


df = pd.read_csv("supermarket_sales_ubunifu.csv")


# In[53]:


df


# In[54]:


df.shape


# In[55]:


df.head()


# In[56]:


df.tail()


# In[57]:


df.dtypes


# In[58]:


df.isnull().sum()


# In[59]:


df.describe()


# In[85]:


df["hour"] = df["Time"].str[:2].astype(int)


# In[86]:


hour = df["hour"]


# In[87]:


hour


# In[88]:


hour.count()


# In[89]:


quantity = df["Quantity"]


# In[ ]:





# In[90]:


hourlysales = df.groupby("hour")["Quantity"].sum()


# In[91]:


hourlysales


# In[92]:


plt.bar(hourlysales.index, hourlysales.values)
plt.title("Quantity sold per hour")
plt.xlabel("hour")
plt.ylabel("Quantity sold")

plt.show()


# In[93]:


totalperhour = df.groupby("hour")["Total"].sum()


# In[94]:


totalperhour


# In[95]:


plt.bar(totalperhour.index, totalperhour.values)
plt.title("Total sales per hour")
plt.xlabel("Hours")
plt.ylabel("Total Sales")
plt.show()


# In[96]:


plt.plot(totalperhour.index, totalperhour.values)
plt.title("Total sales per hour")
plt.xlabel("Hours")
plt.ylabel("Total Sales")
plt.show()


# In[97]:


#In the line graph above the highest total sale hour is 19 and the lowest total sale hour is 17


# In[100]:


#Create Time Buckets
df["Time_period"] = pd.cut(df["hour"],
                          bins = [0, 4, 8, 12, 16, 20, 24],
                          labels = ["0-4", "4-8", "8-12", "12-16", "16-20", "20-24"],
                          right = False)


# In[101]:


print(df[["Time", "hour", "Time_period"]].head())


# In[105]:


total_sales = df.groupby("Time_period")["Total"].sum()


# In[106]:


total_sales


# In[112]:


plt.bar(total_sales.index, total_sales.values)
plt.title("Total Trend By Time Period")
plt.xlabel("Time_period")
plt.ylabel("Total")
plt.show()


# In[110]:


totaltransactions = df.groupby("Time_period")["Quantity"].sum()


# In[108]:


totaltransactions


# In[113]:


plt.plot(totaltransactions.index, totaltransactions.values)
plt.title("Transactions trend by Time Period")
plt.xlabel("Time_period")
plt.ylabel("Quantity")


# In[ ]:


##Business insights 
The supermarket makes more transactions at 7pm and less transactions at 5pm.
More total sales in the supermarket happen between 12 noon and 4pm and less between 8pm and 12 midnight.
Staffing should be increased during afternoon hours.
Promotional campaigns could target low-performing hours.
Inventory replenishment should occur during off-peak periods.

