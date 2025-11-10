import requests
import bs4

output_file = 'licnepal.txt'
with open(output_file,'w') as file:
    # about page
    def about_page():
        file.write('*****ABOUT PAGE*********')
        about_page = requests.get('https://www.licnepal.com.np/aboutus/')
        soup = bs4.BeautifulSoup(about_page.text,'html.parser')

        content = soup.find('div', class_='col-sm-12')
        file.write(f'{content.get_text()}')
    about_page()
    
    file.write('********Product Page*******')
    def product_page(url):
        product_page = requests.get(url)
        soup = bs4.BeautifulSoup(product_page.text, 'html.parser')
        
        file.write('\n----------------------------------------------------------------------------------\n')
        title = soup.find('div' ,class_ = 'section-title')
        file.write(f'\n\nNAME: {title.get_text(strip=True)}')

        main_content = soup.find('div' ,class_ = 'section-content')
        result = ''
        for section in main_content.find_all(['h3','table','p', 'li','#text']):
            text = section.get_text(strip=True)
            
            if section.name == 'h3':
                result = result + '\n\n' + text

            elif section.name == 'table':
                tables = soup.find_all("table")

                for  table in tables:
                    rows = table.find_all("tr")

                    for row in rows:
                        cols = row.find_all(["th", "td"])
                        col_text = [col.get_text(strip=True) for col in cols]
                        result += " | ".join(col_text) + "\n"
            else: 
                result = result + '\n' + text
        
        file.write(result)
    
    urls =[
        'https://www.licnepal.com.np/product_posts/endowment-plan/#',
        'https://www.licnepal.com.np/product_posts/jeevan-anand/',
        'https://www.licnepal.com.np/product_posts/amulya-jeevan/',
        'https://www.licnepal.com.np/product_posts/jeevan-saathi/',
        'https://www.licnepal.com.np/product_posts/jeevan-shree/',
        'https://www.licnepal.com.np/product_posts/new-jeevan-tarang/',
        'https://www.licnepal.com.np/product_posts/bal-unnati-2/',
        'https://www.licnepal.com.np/product_posts/term-micro-insurance/',
        'https://www.licnepal.com.np/product_posts/jeevan-madhur/',
        'https://www.licnepal.com.np/product_posts/money-back-plan/',
        'https://www.licnepal.com.np/product_posts/bima-kiran-plan/',
        'https://www.licnepal.com.np/product_posts/jeevan-astha-plan/',
        'https://www.licnepal.com.np/product_posts/dhan-vristi/',
        'https://www.licnepal.com.np/product_posts/jeevan-bachat/',
        'https://www.licnepal.com.np/product_posts/jeevan-labh/',
        'https://www.licnepal.com.np/product_posts/jeevan-utsav/',
        'https://www.licnepal.com.np/product_posts/endowment-micro-life-insurance-plan/'
    ]
    for url in urls:
     product_page(url)


        
    




    