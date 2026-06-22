import requests
from bs4 import BeautifulSoup
import pandas as pd
def fetch_data():
    
    url = "https://www.reap.com.pk/memberProfile"
    headers = {"User-Agent": "Mozilla/5.0 ..."}
    try:
        response = requests.get(url, headers=headers)
       
        if response.status_code == 200:
           print("Data Fetched Successfully")
           
           soup = BeautifulSoup(response.text, "html.parser")
           table = soup.find_all("table")
           all_members = []
           
           main_table = table[0]
           rows = main_table.find_all("tr")
           for row in rows:
               column = row.find_all("td")
               data = [column.text.strip() for col in column]
               if data:
                all_members.append(data)
                print(f"Fetched data for member: {data[0]}")
                
                
           df = pd.DataFrame(all_members)
           print(df)
            
                
            #print("Data Fetched Successfully")
            #soup = BeautifulSoup(r.text, "html.parser")
            # print(soup.prettify())
            #headings = soup.find_all("h1")
            # print(headings)
        
    except Exception as e:
        print(f"An error occurred: {e}")
        
fetch_data()

    
    