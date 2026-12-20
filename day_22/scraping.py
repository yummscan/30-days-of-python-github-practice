import json
import requests
from bs4 import BeautifulSoup
url = 'https://www.scrapethissite.com/pages/forms/'

response = requests.get(url)
content = response.content # we get all the content from the website
soup = BeautifulSoup(content, 'html.parser') # beautiful soup will give a chance to parse
print(soup.title) # <title>UCI Machine Learning Repository: Data Sets</title>
print(soup.title.get_text()) # UCI Machine Learning Repository: Data Sets
print(soup.body) # gives the whole page on the website
print(response.status_code)

tables = soup.find_all('table', {'class': 'table'})
# We are targeting the table with cellpadding attribute with the value of 3
# We can select using id, class or HTML tag , for more information check the beautifulsoup doc
table = tables[0] # the result is a list, we are taking out data from it
rows = table.find_all('tr')
data = []
for row in rows[1:]:
    cells = row.find_all('td')
    data.append({'Team Name': cells[0].text.strip(),'Year': cells[1].text.strip(), 'Wins': cells[2].text.strip()})
with open('day_22/teams.json', 'w') as file:
    json.dump(data, file, indent=4)
