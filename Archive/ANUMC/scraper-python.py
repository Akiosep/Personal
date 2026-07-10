# -*- coding: utf-8 -*-
"""
Created on Mon Oct 28 13:46:20 2024

@author: Moi
"""

# scraper-python.py
# To run this script, paste `python scraper-python.py` in the terminal

import requests
from bs4 import BeautifulSoup

attendees = []

def scrape():
    

    
    # URL of the login page
    login_url = 'https://anumc.org.au/user/login'
    
    payload = {
    'username': 'u7295607@anu.edu.au',
    'password': 'iQRtK9vY84gM5Ui'
    }
    
    # Create a session to persist cookies
    session = requests.Session()
    
    session.headers.update({
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Referer': login_url,
    'Content-Type': 'application/x-www-form-urlencoded'
})
    
    # Log in
    login_response = session.post(login_url, data=payload)
    
    print(login_response.url)
    
    
    # Now try logging in again with the updated payload
    login_response = session.post(login_url, data=payload)
        
    #print(login_response.text[:1000])

    
    
    
    if login_response.ok:
        print("okay")
        
      ##  print(session.cookies)
        
        '''
        target_url = 'https://anumc.org.au/node/17232'
        
        response = session.get(target_url)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Example: Find the span element with the specific class
        title_span = soup.find('span', class_='field field--name-title field--type-string field--label-hidden')
        
        print(title_span.text.strip())
        
        # Check if the title matches "triprego from python"
        if title_span and title_span.text.strip() == "triprego from python":
            # Your code here
            print("")
            
        '''
        
        '''
        start_at = 17232
        searching = True
        while searching :
            
            # URL you want to access after logging in
            target_url = 'https://anumc.org.au/node/' + str(start_at) 
            
            response = session.get(target_url)
            soup = BeautifulSoup(response.text, 'html.parser')


            # Example: Find the span element with the specific class
            title_span = soup.find('span', class_='field field--name-title field--type-string field--label-hidden')

            # Check if the title matches "triprego from python"
            if title_span and title_span.text.strip() == "triprego from python":
                print("yes")
            else :
                print(title_span)
            
            searching = False
            '''
    else:
        print("Login failed")


    

        
        
        
        
        '''
        title_span = soup.find('span', class_='field field--name-title field--type-string field--label-hidden')

        print(title_span)

        if title_span and title_span.text.strip() == "triprego from python":
            # Your code here
            print("Title is 'triprego from python'.")
        else:
            print("No")
        
        
        title = soup.select_one('h1').text
        text = soup.select_one('p').text
        link = soup.select_one('a').get('href')

        print(title)
        print(text)
        print(link)
        '''
        
        searching = False
    




if __name__ == '__main__':
    scrape()


