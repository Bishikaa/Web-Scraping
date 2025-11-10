import requests
import bs4

output_file = 'relaible.txt'
with open(output_file,'w') as file:
    def page(url):
        page = requests.get(url)
        soup = bs4.BeautifulSoup(page.text, 'html.parser')

        main_content = soup.find('div', class_ = 'post-body')
        result = ''
        for content in main_content.find_all(['h2','p','table','ul','ol']):
            if content.name == 'h2':
                text = f'\nINSURNANCE NAME: {content.get_text(strip=True).upper()}\n'
                result +=  text

            elif content.name == 'table':
                rows = content.find_all("tr")  # only find rows *inside this table*
                for row in rows:
                    cols = row.find_all(["th", "td"])
                    col_text = [col.get_text(strip=True) for col in cols]
                    result += " | ".join(col_text) + "\n"
            
            else:
                text = content.get_text(strip=True)
                result += '\n' + text

        file.write(result)
        file.write(f'\n--------------------------------------------------------------------')
    

    urls= [
        'https://reliablelife.com.np/endowment-life-insurance/',
        'https://reliablelife.com.np/reliable-dhanapati-life-insurance/',
        'https://reliablelife.com.np/a-flexible-solutions-secure-the-future-protects-whats-important/',
        'https://reliablelife.com.np/reliable-anticipated-plan/',
    ]
    for url in urls:
        page(url)
        