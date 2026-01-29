from bs4 import BeautifulSoup

with open ('bsguide.html','r',encoding='utf-8') as f :
    html_content = f.read()
# print(html_content)

soup = BeautifulSoup(html_content, 'html.parser')

# this finds the first title tag 
title = soup.find('title')
print(title)            # <title>Book Store</title>

# this finds all a tags 
anchors = soup.find_all('a')

for a in anchors :
    print(a.get_text()) # prints the text inside the tag
    print(a.get('href')) # prints the attirbute 'href' value

# Find by tag name
soup.find('div')          # First <div>
soup.find_all('a')        # All <a> tags


#Find by class 
soup.find('div', class_='quote')           # Note: class_ not class
soup.find_all('span', class_='text')

# find by ID
soup.find('div',id='header')

# CSS selectors

# Same as find() - first match
quote = soup.select_one('.quote')

# Same as find_all() - all matches
all_quotes = soup.select('.quote')

soup.select('.quote')      # By class
soup.select('#header')     # By ID
soup.select('div.quote')   # div with class quote
soup.select('.quote .text') # .text inside .quote
