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

attendees = []

with requests.session() as s:
    # This logs into the session, s, at the login url using
    # the correct credentials.
    s.post(loginurl, data=payload)
    
    # This is the event we wish to start from
    node_number = 17331
    max_number = 17360
    
    # This "remembers" our starting node and checks whether
    # the triprego links to the trip we're scraping from.
    searching = True
    while node_number < max_number:
        
        # Progrss bar
        #if (node_number % 10 == 0):
        #    print(node_number)
        
        # URL of the trip page in this iteration.
        target_url = 'https://anumc.org.au/node/' + str(node_number) 
        
        # Page plus soup-parser
        response = s.get(target_url)
        soup = BeautifulSoup(response.text, 'html.parser')
    
        # Find the title
        title_span = soup.find('span', class_='field field--name-title field--type-string field--label-hidden') 
    
        # Check if the title matches "triprego from python"
        if title_span and title_span.text.strip() == "triprego from python":
            #print("triprego from python")
 
            # Find the name of the person going
            outer_span = soup.find('span', class_='field field--name-uid field--type-entity-reference field--label-hidden')

            # Find the inner <span> within the outer <span>
            if outer_span:
                inner_span = outer_span.find('span')  # This finds the nested <span>
                if inner_span:
                    if inner_span.text == "Martin Miculka": 
                        print("bingo!!!")
                        print()
                        attendees.append((inner_span.text,node_number))

        # Check if we've exceeded the number of pages
        #h1_tag = soup.find('h1', class_='display-4 text-center page-title pt-4 pb-3 fancy-title')
        #if h1_tag and h1_tag.text.strip() == "Page not found":
            #searching = False
        
        node_number += 1
        
for entry in attendees:
    print()
    print(entry[0] + ", " + str(entry[1]))
