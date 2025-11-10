import requests
import bs4

output_file = 'sunlife.txt'
with open(output_file,'w') as file:
    def product_page(url):
        product_page = requests.get(url)
        soup = bs4.BeautifulSoup(product_page.text,'html.parser')

        main_content = soup.find('div', class_ = 'col-md-8')
        result = ''
        for content in main_content.find_all(['h1','p','table','ul','ol']):
            if content.name == 'h1':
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
        file.write('-'*50)


    urls = [
        'https://sunlife.com.np/sunlife-endowment-assurance/',
        'https://sunlife.com.np/make-a-claim/',
        'https://sunlife.com.np/starting-a-business/',
        'https://sunlife.com.np/starting-a-business-2/',
        'https://sunlife.com.np/starting-a-business-3/',
        'https://sunlife.com.np/limited-payment-endowment-dhanadhanya-jeevan-beema/',
        'https://sunlife.com.np/group-term-assurance-samuhik-myadi-jeevan-beema/',
        'https://sunlife.com.np/group-term-assurance-samuhik-myadi-jeevan-beema/',
        'https://sunlife.com.np/group-term-assurance-samuhik-myadi-jeevan-beema/',
        'https://sunlife.com.np/just-5-rupee-per-day-to-get-10-lakhs-benefit/',
        'https://sunlife.com.np/dhananjaya-yearly-moneyback-endowment/',
        'https://sunlife.com.np/myadi-laghu-samyukta-jeevan-beema-yojana/',
        'https://sunlife.com.np/sun-life-endowment-golden-plan/'

    ]
    for url in urls:
        product_page(url)
