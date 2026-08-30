#!/usr/bin/env python
# coding: utf-8

# In[1]:


from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName('dummy_transformation').getOrCreate()


# Reading data from minio 

# In[2]:


matches = spark.read.format('csv').option('header',True).load('../data/matches.csv')
display(matches.limit(5).toPandas())

match_details = spark.read.format('csv').option('header',True).load('../data/match_details.csv')
display(match_details.limit(5).toPandas())


# Question we want to answer is - which player has won maximum gmes

# In[3]:


def max_game_team(spark,df):
    df = df.filter(col('did_win')==1)
    # df = df.groupBy('player_gametag').agg(count('*').alias('games_won')).orderBy(col('games_won').desc())
    df = df.groupBy('player_gamertag').agg(count('did_win').alias('games_won'))
    df = df.filter(col('games_won')==df.select('games_won').agg(max('games_won')).collect()[0][0])
    return df


# In[4]:


max_game_team(spark,match_details).show()


# In[8]:


match_details.filter(col('did_win')==1).groupBy('player_gamertag').agg(count('did_win').alias('games_won')).select('games_won').agg(max('games_won')).collect()[0]


# In[ ]:




