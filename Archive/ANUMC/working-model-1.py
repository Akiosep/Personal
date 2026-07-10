# Testing grounds



'''
## Post Request URL
https://anumc.org.au/user/login

    payload = {
    'username': 'u7295607@anu.edu.au',
    'password': 'iQRtK9vY84gM5Ui'
    }

## Form data
name: u7295607@anu.edu.au
pass: iQRtK9vY84gM5Ui
form_build_id: form-CXf-UPxSCkSrls8OOxXuIX5_L1A8NksQuSqOYAxo9dE
form_id: user_login_form
op: Log in


## Get Request URL
https://anumc.org.au/user/1359?check_logged_in=1
'''

import requests
from bs4 import BeautifulSoup 

loginurl = ('https://anumc.org.au/user/login')
secure_url = ('https://anumc.org.au/user/1359?check_logged_in=1 ')

payload = {
    'name': 'u7295607@anu.edu.au',
    'pass': 'iQRtK9vY84gM5Ui',
    'form_build_id': 'form-CXf-UPxSCkSrls8OOxXuIX5_L1A8NksQuSqOYAxo9dE',
    'form_id': 'user_login_form',
    'op': 'Log in'
    }

with requests.session() as s:
    r = s.post(loginurl, data=payload)
    
    if "Indiana Wilson" in r.text: 
        print ("I'm in...")
    else:
        print("Their firewall is too strong...")
        
    r2 = s.get(secure_url)
    soup = BeautifulSoup(r2.content, 'html.parser')
    print(soup.prettify()[:1000])



#r = requests.post(loginurl, data=payload)

#print(r.text)






