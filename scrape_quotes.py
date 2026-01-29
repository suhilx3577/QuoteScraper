from bs4 import BeautifulSoup
import requests
import csv

def scrape_quotes (num_of_pages):
    """ 
    Scrape Quotes from quotes.toscrape.com 

    Args : num_of_pages : Number of Pages to Scrape
    Returns : List of Quote dictionaries
    
    """
    all_quotes = []
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36'
    }
    base_url ="https://quotes.toscrape.com/page/{}"



    for page in range (1,num_of_pages+1):

        url = base_url.format(page)

        print(f"📥 Scraping page {page}...")

        resp = requests.get(url,headers=headers)
        resp.encoding = 'utf-8'

        if resp.status_code!=200:
            print(f"Failed to fetch page {page} : {resp.status_code}")
            continue

        print(f"✓ Found {len(quotes)} quotes on page {page}") 

        soup = BeautifulSoup(resp.text,'html.parser')

        # find all quotes using classname 
        quotes = soup.find_all('div', class_="quote")

        # for each quote extract quote, author, tags
        for q in quotes :
            
            quote = q.find('span', class_='text').get_text()

            author = q.find('small', class_='author').get_text()

            all_tags = q.find_all('a', class_='tag')

            quote_data = {
                'quote': quote,
                'author': author,
                'tags':",".join([tag.text for tag in all_tags])
            }

            all_quotes.append(quote_data)
    return all_quotes

def save_to_csv(quotes, filename='quotes.csv'):

    if not quotes :
        print("no quotes to save")
        return
    
    with open (filename,'w',newline='',encoding='utf-8-sig') as f :
        writer = csv.DictWriter(f,fieldnames=['quote','author','tags'])
        writer.writeheader()
        writer.writerows(quotes)

    
def main():
    quotes = scrape_quotes(2)

    print("\n📝 PREVIEW:")
    for i, q in enumerate(quotes[:3], 1):
        print(f"\n{i}. {q['quote']}")
        print(f"   — {q['author']}")
        print(f"   Tags: {q['tags']}")
    save_to_csv(quotes)

    print("saved to CSV")

if __name__ == "__main__":
    main()
