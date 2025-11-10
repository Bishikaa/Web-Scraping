import requests
import bs4

output_file = 'npealiinsurance.txt' 
with open(output_file,'w') as file:
    # about page
    about_page = requests.get('https://en.nepalinsurance.com/company-info')
    soup = bs4.BeautifulSoup(about_page.text, 'html.parser')
    
    page = soup.find('div', class_ ='meta__company')
    file.write(page.get_text())



