import requests 
import bs4

output_file = 'suryajyoti.txt'
criteria_file = 'criteria.txt'
with open(output_file,'w') as file:
    # ABOUTPAGE
    aboutpage = requests.get('https://suryajyotilife.com/introduction')
    soup = bs4.BeautifulSoup(aboutpage.text, 'html.parser')

    header = soup.find('h1')
    file.write(f'{header.text.upper()}\n')

    about = soup.find_all('div', class_ = 'col-lg-12')
    for section in about:
        file.write(f'{section.text.strip()} \n')

    file.write('-'*120)

    def plan(url,plan):
        page = requests.get(url)
        soup = bs4.BeautifulSoup(page.text, 'html.parser')

        plan_name = plan
        
        insurance_name = soup.find('h1')

        main_content = soup.find('div', class_ = 'col-md-9 pd-right')

        result = ''
        for section in main_content.find_all(['h3','table', 'li','#text']):
            text = section.get_text(strip=True)

            if section.name == 'table':
                tables = soup.find_all("table")

                for  table in tables:
                    rows = table.find_all("tr")

                    for row in rows:
                        cols = row.find_all(["th", "td"])
                        col_text = [col.get_text(strip=True) for col in cols]
                        result += " | ".join(col_text) + "\n"
            
            else: 
                result = result + '\n' + text
        
        file.write(f'\n------{plan_name.upper()}--------\n')
        file.write(f'\nINSURANCE NAME: {insurance_name.get_text()}\n')
        file.write(result)

    plan('https://suryajyotilife.com/products/endowment-plan/surya-jyoti-surakshit-bhawishya-jeevan-beema-endowment-cum-whole-life-plan','Endowment plan')
    plan('https://suryajyotilife.com/products/endowment-plan/surya-jyoti-susanrakshit-endowment-plan','Endowment plan')
    plan('https://suryajyotilife.com/products/endowment-plan/surya-jyoti-group-endownment-policy-with-profits','Enodowment plan')
    plan('https://suryajyotilife.com/products/money-back-plan/surya-money-back-plan-20-years','Money back plan')
    plan('https://suryajyotilife.com/products/single-limited-plan/surya-jyoti-chaurasi-puja-limited-payment-anticipate','Money back plan')
    plan('https://suryajyotilife.com/products/money-back-plan/jyoti-dhan-laav-jeevan-beema-money-back-plan','money back plan')
    plan('https://suryajyotilife.com/products/money-back-plan/surya-yearly-money-back-plan','money back plan')
    plan('https://suryajyotilife.com/products/money-back-plan/surya-jyoti-three-20-dhan-bahar-jeevan-beema-j-320','money back plan')
    plan('https://suryajyotilife.com/products/child-plan/suryajyoti-naulo-baal-jeevan-beema','child plan')
    plan('https://suryajyotilife.com/products/single-limited-plan/surya-jyoti-ekal-sawadik-jeevan-beema-single-payment-endowment-plan','single and limited plan')
    plan('https://suryajyotilife.com/products/single-limited-plan/surya-jyoti-simit-awadhi-jeevan-beema-limited-payment-endowment-plan','single and limited plan')
    plan('https://suryajyotilife.com/products/term-plan/surya-jyoti-suraksha-kawaj','term and whole life plan')
    plan('https://suryajyotilife.com/products/term-plan/group-term-assurance-plan','term and whole life plan')
    plan('https://suryajyotilife.com/products/term-plan/foreign-employment-term-life-insurance','term and whole life plan')


    rider = requests.get('https://suryajyotilife.com/Critical-Illness-Rider')
    soup = bs4.BeautifulSoup(rider.text, 'html.parser')

    plan_name = f'\n\n-------CRITICAL ILLNESS RIDER----------'
    file.write(f'{plan_name}')
    insurance_name = soup.find('h1')
    file.write(f'\n\nInsurance Name: {insurance_name.text}')

    main_content = soup.find('div', class_ = 'col-lg-12')
    output = ""

    for tag in main_content.find_all(['h3','tr' ,'p', 'li']):
        text = tag.get_text(strip=True)
        

        if tag.name == 'h3':
            output += '\n\n' + text # Add space AFTER h3
        else:
            output += '\n' + text

    file.write(output)

    def customer_care(url,class_name):
        page = requests.get(url)
        soup = bs4.BeautifulSoup(page.text,'html.parser')

        header = soup.find('h1')
        file.write(f'\n\n{header.text.upper()}')

        main_content = soup.find('div',class_ = class_name)
        output = ''

        for section in main_content.find_all(['h1','h3','p']):
            text = section.get_text(strip=True)

            if section.name == 'h3':
                output += '\n\n' + text          
            else:
                output += '\n' + text
        
        file.write(output)
    
    customer_care('https://suryajyotilife.com/customer-care/loan-against-policy', 'col-lg-9 pd-right')
    customer_care('https://suryajyotilife.com/suryajyoticares','newslist')
    customer_care('https://suryajyotilife.com/online-payment','col-lg-12')
    customer_care('https://suryajyotilife.com/customer-care/suryajyoti-dynamic-qr','col-lg-9 pd-right')
    customer_care('https://suryajyotilife.com/customer-care/mobile-app-login-guide','col-lg-12')







    


