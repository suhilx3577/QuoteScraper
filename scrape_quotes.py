from bs4 import BeautifulSoup
import requests

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36'
}

resp = requests.get("https://quotes.toscrape.com/",headers=headers)
html_content = resp.content

soup = BeautifulSoup(html_content,'html.parser')
