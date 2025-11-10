import requests
import bs4

output_file = 'prabhumahalaxmi.txt'
with open(output_file,'w') as file:
    def product_page(url):
        product_page = requests.get(url)
        soup = bs4.BeautifulSoup(product_page.text,'html.parser')
        main_content = soup.find('div')
        print(main_content)
    product_page('https://pmlil.com/insurance-plan/super-surakshit-beema')


    #     main_content = soup.find('div', class_='flex flex-col gap-10')
    #     result = ''
    #     for content in main_content.find_all(['h1','h2','p','table','li']):
    #         if content.name == 'h1':
    #             text = f'\nINSURNANCE NAME: {content.get_text(strip=True).upper()}\n'
    #             result +=  text

    #         elif content.name == 'table':
    #             rows = content.find_all("tr")  # only find rows *inside this table*
    #             for row in rows:
    #                 cols = row.find_all(["th", "td"])
    #                 col_text = [col.get_text(strip=True) for col in cols]
    #                 result += " | ".join(col_text) + "\n"
            
    #         else:
    #             text = content.get_text(strip=True)
    #             result += '\n' + text

    # product_page('https://pmlil.com/insurance-plan/super-surakshit-beema')

# from requests_html import HTMLSession

# session = HTMLSession()
# url = 'https://pmlil.com/insurance-plan/super-surakshit-beema'
# response = session.get(url)
# response.html.render(sleep=2)  # Wait for JS

# main_content = response.html.find('div.flex.flex-col.gap-10', first=True)

# if main_content:
#     print(main_content.text)
# else:
#     print("❌ Could not find content.")
