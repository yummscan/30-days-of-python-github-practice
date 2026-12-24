import pandas as pd

#first five rows
df = pd.read_csv('day_25/hacker_news.csv')
print(df.head())

#last five rows
print(df.tail())

#print title column
print(df['title'])

#Count the number of rows and columns
print(df.shape)
#Filter the titles which contain python
python_matches = df['title'].str.contains('python')
print(df[python_matches])
#Filter the titles which contain JavaScript
js_matches = df['title'].str.contains('JavaScript')
print(df[js_matches])
#Explore the data and make sense of it(5 number summary)
print(df[['num_points', 'num_comments']].describe())