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

attendees = []

with requests.session() as s:
    # This logs into the session, s, at the login url using
    # the correct credentials.
    s.post(loginurl, data=payload)
    
    # This is the event we wish to start from
    node_number = 20834
    max_number = 20950
    
    # This "remembers" our starting node and checks whether
    # the triprego links to the trip we're scraping from.
    target_href = "/node/"+ str(node_number)
    
    searching = True
    while node_number < max_number :
        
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
            
            links = soup.find_all('a')

            # Check each link's href attribute (idk what href is, but this 
            # is the part that links to the trip)
            correct_trip = False;
            for link in links:
                href = link.get('href')  # Get the href attribute
                if href == target_href:
                    correct_trip = True;
                    #print("trip is correct")

            if correct_trip:
                
                # Find the name of the person going
                outer_span = soup.find('span', class_='field field--name-uid field--type-entity-reference field--label-hidden')

                # Find the inner <span> within the outer <span>
                if outer_span:
                    inner_span = outer_span.find('span')  # This finds the nested <span>
                    if inner_span:
                        #print(inner_span.text)  # Output: Callum Neal
                        #print(node_number)
                        #print()
                        attendees.append((inner_span.text,node_number))
        
        node_number += 1
        
for entry in attendees:
    print(entry[0] + ", " + str(entry[1]))
    
   # r = s.get(secure_url)
   # soup = BeautifulSoup(r.content, 'html.parser')
   # print(soup.prettify()[:1000])



#r = requests.post(loginurl, data=payload)

#print(r.text)
