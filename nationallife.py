import requests
import bs4


output_file = 'nationallife.txt'
with open (output_file,'w') as file:
    file.write('******************* ABOUT PAGE *********************')
    # about page
    def about_page(url):
        about_page = requests.get(url)
        soup = bs4.BeautifulSoup(about_page.text,'html.parser')

        # header
        title = soup.find('div', class_= 'inner-content-title')
        file.write(f'\n--------------------------------------------------------------\nTITLE: {title.get_text(strip=True)}')

        main_content = soup.find('div', class_ = 'inner-content')
        
        for section in main_content.find_all(['p', 'table','h2','li']):
                if section.name == 'table':
                    rows = section.find_all('tr')
                    for row in rows:
                        cols = row.find_all(['th', 'td'])
                        col_text = [col.get_text(strip=True) for col in cols]
                        line = ' | '.join(col_text)
                        file.write(line + '\n')
                else:
                     file.write(f'\n{section.get_text()}')

    
    about_page('https://nationallife.com.np/company-overview')
    about_page('https://nationallife.com.np/vision-mission-objectives-and-goals')
    about_page('https://nationallife.com.np/board-of-directors')
    about_page('https://nationallife.com.np/aims')
    about_page('https://nationallife.com.np/reinsurance')
    about_page('https://nationallife.com.np/technology')

    file.write('\n\n*************** PRODUCT PAGE ****************')
    def product(url,plan_name):
        file.write(f'\n\n-------{plan_name.upper()}--------\n')
        product_page = requests.get(url)
        soup = bs4.BeautifulSoup(product_page.text, 'html.parser')

        title = soup.find('div' ,class_ ='inner-content-title')
        file.write(f'\nINSURANCE NAME:{title.get_text(strip=True)}\n')
        main_content = soup.find('div', class_ = 'inner-content')
        result = ''

        for section in main_content.find_all(['br','strong','li','table','span','p']):
            if section.name == 'table':
                tables = soup.find_all('table')

                for table in tables:
                    rows = table.find_all('tr')

                    for row in rows:
                        cols = row.find_all(['th', 'td'])
                        col_text = [col.get_text(strip=True) for col in cols]
                        result += ' | '.join(col_text)
                        file.write(result + '\n')

            else:
                file.write(f'\n{section.get_text(strip=True)}')

    product('https://nationallife.com.np/jeewan-shree-sabadhik-amrit-plan','Endowment assurance plan')
    product('https://nationallife.com.np/traditional-endowment-assurance-policy','Endowment assurance plan')
    product('https://nationallife.com.np/jeevan-amrit-endowment-cum-whole-life-plan','endowment assurance plan')
    product('https://nationallife.com.np/anticipated-endowment-plan1','endowment assurance plan')
    product('https://nationallife.com.np/dampati-amrit-sawadhik-jeevan-beema1','endowment assurance plan')   
    product('https://nationallife.com.np/bachat-amrit-sawadhik-jeevan-beema-yojana1','endowment assurance plan')  
    product('https://nationallife.com.np/bachat-amrit-sawadhik-jeevan-beema-yojana1','endowment assurance plan') 
    product('https://nationallife.com.np/amrit-shree-anticipated-endowment-and-whole-life-plan','endowment assurance plan')  
    product('https://nationallife.com.np/sanjivani-sawadhik-amrit-jeevan-bimalekh','endowment assurance plan')
    product('https://nationallife.com.np/bal-amrit-4-endowment-policy','childrens plan')   
    product('https://nationallife.com.np/bal-bhagyodaya-anticipated-endowment1','childrens plan')   
    product('https://nationallife.com.np/amrit-barsaha-money-back-policy1','money back plan')   
    product('https://nationallife.com.np/anticipated-endowment-plan2','money back plan')  
    product('https://nationallife.com.np/bal-bhagyodaya-plan','money back plan')
    product('https://nationallife.com.np/amrit-shree-money-back','money back plan')
    product('https://nationallife.com.np/jeevan-amrit-endowment-cum-whole-life1','whole life plan')
    product('https://nationallife.com.np/amrit-shree-endowment-plan','whole life plan')
    product('https://nationallife.com.np/saral-amrit-term-insurance2','terms assurance plans')
    product('https://nationallife.com.np/baideshik-rojgar-jeevan-beema1','terms assurance plans')
    product('https://nationallife.com.np/pension-plan1','retirement plan')
    product('https://nationallife.com.np/yakal-sanjeevani-sabadhik-amrit','single premium plan')
    product('https://nationallife.com.np/yakal-sabadhik-amrita','single premium plan')



        


    
