import requests
import bs4

output_file = 'sanima.txt'
with open(output_file, 'w') as file:

    def about_page():
        about_page = requests.get('https://www.sanimareliancelife.com/introduction', verify=False)
        soup = bs4.BeautifulSoup(about_page.text, 'html.parser')

        title = soup.find('h1')
        file.write(title.get_text(strip=True).upper())

        main_content = soup.find('div', class_ = 'editor-box')
        file.write(main_content.get_text())
        file.write(f'\n--------------------------------------------------------------------')

    def pages(url):
        pages = requests.get(url, verify=False)
        soup = bs4.BeautifulSoup(pages.text, 'html.parser')


        title = soup.find('h2')
        if title:
            file.write(f'\n\nINSURANCE NAME:{title.get_text(strip=True).upper()}\n\n')

        main_content = soup.find('div', class_='editor-box')
        result = ''
        for section in main_content.find_all(['h3', 'table', 'p', 'li', 'span']):
            if section.name == 'h3':
                text = section.get_text(strip=True)
                result += '\n\n' + text

            elif section.name == 'table':
                rows = section.find_all("tr")  # only find rows *inside this table*
                for row in rows:
                    cols = row.find_all(["th", "td"])
                    col_text = [col.get_text(strip=True) for col in cols]
                    result += " | ".join(col_text) + "\n"

            else:
                text = section.get_text(strip=True)
                result += '\n' + text

        file.write(result)
        file.write(f'\n--------------------------------------------------------------------')
    
    urls = [
        'https://www.sanimareliancelife.com/joint-life-endowment-assurance-policy',
        'https://www.sanimareliancelife.com/limited-payment-endowment-assurance-cum-whole-life-policy',
        'https://www.sanimareliancelife.com/triple-endowment-assurance-policy',
        'https://www.sanimareliancelife.com/limited-endowment-assurance',
        'https://www.sanimareliancelife.com/modified-annual-money-back-policy',
        'https://www.sanimareliancelife.com/money-back-12-15-20-years-policy',
        'https://www.sanimareliancelife.com/endowment-mero-sunishchit-pratiphal-assurance-plan',
        'https://www.sanimareliancelife.com/endowment-saral-assurance-policy',
        'https://www.sanimareliancelife.com/child-mero-mutu-assurance-plan',
        'https://www.sanimareliancelife.com/endowment-assurance-cum-whole-life',
        'https://www.sanimareliancelife.com/term-assurance-policy'
    ]
    about_page()
    for url in urls:
        pages(url)









