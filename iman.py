import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def scrape_all_reap_members():

    base_url = "https://www.reap.com.pk"
    list_url = f"{base_url}/memberProfile"

    # Browser identity taake block na ho
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    print("--- STEP 1: Sab members ke links jama kiye ja rahe hain ---")

    try:
        response = requests.get(list_url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')

        # Sary links nikalna
        member_links = []

        for a in soup.find_all('a', href=True):

            if '/memberDetails/' in a['href']:

                full_link = (
                    base_url + a['href']
                    if a['href'].startswith('/')
                    else a['href']
                )

                if full_link not in member_links:
                    member_links.append(full_link)

        total_members = len(member_links)

        print(f"Mubarak ho! {total_members} members mil gaye hain.")
        print("--- STEP 2: Har member ki detail fetch ki ja rahi hai ---")

        all_data = []

        for index, link in enumerate(member_links):

            if (index + 1) % 10 == 0:
                print(f"Progress: {index + 1}/{total_members}")

            try:
                res = requests.get(link, headers=headers, timeout=15)

                detail_soup = BeautifulSoup(res.text, 'html.parser')

                member_info = {
                    "Profile Link": link
                }

                rows = detail_soup.find_all('tr')

                for row in rows:

                    cols = row.find_all(['td', 'th'])

                    if len(cols) == 2:

                        label = cols[0].text.strip().replace(':', '')
                        value = cols[1].text.strip()

                        member_info[label] = value

                all_data.append(member_info)

                time.sleep(0.2)

            except Exception as e:
                print(f"Link {link} par masla aaya: {e}")
                continue

        if all_data:

            df = pd.DataFrame(all_data)

            try:
                file_name_xlsx = "REAP_All_Members_Final.xlsx"

                df.to_excel(file_name_xlsx, index=False)

                print(f"Done! Data '{file_name_xlsx}' mein save ho gaya.")

            except Exception:

                file_name_csv = "REAP_All_Members_Final.csv"

                df.to_csv(file_name_csv, index=False)

                print(f"CSV file save ho gayi: {file_name_csv}")

        else:
            print("Koi data jama nahi ho saka.")

    except Exception as e:
        print(f"Main Error: {e}")


if __name__ == "__main__":
    scrape_all_reap_members()