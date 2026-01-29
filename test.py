import requests

url = "https://quotes.toscrape.com"
headers  = {
    'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
    # 'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    # 'Accept-Language': 'en-US,en;q=0.5',
    # 'Accept-Encoding': 'gzip, deflate, br',
    # 'DNT': '1',
    # 'Connection': 'keep-alive',
    # 'Upgrade-Insecure-Requests': '1',
    # 'Sec-Fetch-Dest': 'document',
    # 'Sec-Fetch-Mode': 'navigate',
    # 'Sec-Fetch-Site': 'none',
}

resp = requests.get(url,headers=headers)

if resp.status_code == 200 :
    print(f"Success with status Code : {resp.status_code} ")
    print(f"Content-Type : {resp.headers.get('Content-Type')}")

    if 'html' in resp.headers.get('Content-Type',''):
        print("received HTML ( good for scraping )")

    with open ("response.html",'w',encoding='utf-8') as f:
        f.write(resp.text)

else :
    print(f"Error : Failed with Status Code : {resp.status_code}" )
    # print(f"response text is : \n {resp.text}")

