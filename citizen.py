import requests
import bs4

output_file = 'citizen.txt'
with open(output_file,'w') as file:
    def product_page(url):
        product_page = requests.get(url)
        soup = bs4.BeautifulSoup(product_page.text, 'html.parser')

        main_content = soup.find('div', class_ = 'dt-media-detail')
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

    urls=[
        'https://citizenlifenepal.com/citizen-savings-growth-plan/',
        'https://citizenlifenepal.com/foreign-employment-term-life-policy/',
        'https://citizenlifenepal.com/citizen-group-term-insurance-plan/',
        'https://citizenlifenepal.com/citizen-samuhik-myadi-jeevan-beema-yojana/',
        'https://citizenlifenepal.com/citizen-regular-pay-endowment-insurance-plan/',
        'https://citizenlifenepal.com/citizen-regular-pay-money-back-insurance-plan/',
        'https://citizenlifenepal.com/citizen-annual-money-back-insurance-plan/',
        'https://citizenlifenepal.com/planning-retirement-financial-areas-for-empty-nesters/',
        'https://citizenlifenepal.com/planning-retirement-financial-areas-for-empty-nesters-2/',
        'https://citizenlifenepal.com/critical-illness-rider/'
    ]
    for url in urls:
        product_page(url)
