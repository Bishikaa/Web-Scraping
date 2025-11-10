import requests
import bs4

# about_page
output_file = 'metlife.txt'
with open(output_file,'w') as f:
    def about_page():
        about_page = requests.get('https://www.metlife.com.np/en/about-us/overview/about-metlife-nepal/')
        soup = bs4.BeautifulSoup(about_page.text,'html.parser')

        about_text = soup.find('div' ,class_ ='featured-promo__content button')
        f.write(about_text.get_text())

        about_nepal = soup.find('div' ,class_ ='col-12 col-sm-6 featured-promo__content-column d-none d-sm-block')
        f.write(about_nepal.get_text())

        f.write("PURPOSE")
        about_purpose = soup.find('div' ,class_ ='product-descriptionTile')
        f.write(about_purpose.get_text())


    about_page()

                                   
                                   
                                   
                                   
                                    # 'col-12 col-sm-6 featured-promo__content-column d-none d-sm-block',class_= 'product-info-container__tile-container aos-init aos-animate', class_ = 'row')
