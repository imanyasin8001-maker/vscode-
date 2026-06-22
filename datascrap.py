

import requests                      # For making HTTP requests (downloading web pages)
from bs4 import BeautifulSoup        # For parsing HTML and finding elements
import csv                           # For saving data as a CSV (spreadsheet) file
import time                          # For adding delays between requests (polite scraping)
import re                            # For finding emails using regex patterns


# ─── CONFIGURATION ────────────────────────────────────────────────────────────

BASE_URL = "https://www.reap.com.pk"
MEMBER_LIST_URL = f"{BASE_URL}/memberProfile"
OUTPUT_FILE = "reap_members.csv"

# Pretend to be a real browser so the server accepts our requests
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

# How many seconds to wait between requests (be polite to the server)
DELAY_SECONDS = 1.0

# Set to True to scrape all members; False to only scrape the first 10 (for testing)
SCRAPE_ALL = False


# ─── STEP 1: Fetch the member list page ───────────────────────────────────────

def get_member_list():
    """
    Downloads the member profile page and extracts:
    - Member name
    - Company name
    - Detail page URL (to look for emails)
    Returns a list of dictionaries.
    """
    print(f"Fetching member list from: {MEMBER_LIST_URL}")

    response = requests.get(MEMBER_LIST_URL, headers=HEADERS, timeout=10)

    # Check if the request was successful (status code 200 = OK)
    if response.status_code != 200:
        print(f"ERROR: Could not fetch page. Status code: {response.status_code}")
        return []

    # Parse the HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Find the table containing member data
    table = soup.find("table")

    if not table:
        print("ERROR: No table found on the page.")
        return []

    members = []

    # Loop through each row in the table (skip the header row with <th> tags)
    rows = table.find_all("tr")
    print(f"Found {len(rows)} rows in the table (including header).")

    for row in rows:
        cells = row.find_all("td")  # <td> = table data cell (not a header)

        # We expect 4 columns: Membership#, Name, Company Name, Action
        if len(cells) < 4:
            continue  # Skip rows that don't have enough columns (e.g., header row)

        membership_num = cells[0].get_text(strip=True)
        name           = cells[1].get_text(strip=True)
        company        = cells[2].get_text(strip=True)

        # Extract the detail page link from the "View Details" button
        link_tag = cells[3].find("a")
        detail_url = BASE_URL + link_tag["href"] if link_tag else None

        members.append({
            "membership_num": membership_num,
            "name": name,
            "company": company,
            "detail_url": detail_url,
            "email": ""  # Will try to fill this in Step 2
        })

    return members


# ─── STEP 2: Try to find email on each member's detail page ───────────────────

def find_email_on_page(url):
    """
    Visits a member's detail page and tries to find any email address.
    Returns the email as a string, or "" if none found.
    """
    if not url:
        return ""

    try:
        response = requests.get(url, headers=HEADERS, timeout=10)

        if response.status_code != 200:
            return ""

        soup = BeautifulSoup(response.text, "html.parser")

        # METHOD 1: Look for mailto: links  (e.g., <a href="mailto:someone@email.com">)
        mailto = soup.find("a", href=re.compile(r"^mailto:"))
        if mailto:
            # Extract just the email part (remove "mailto:")
            return mailto["href"].replace("mailto:", "").strip()

        # METHOD 2: Search all visible text for an email pattern using regex
        page_text = soup.get_text()
        email_pattern = r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}"
        emails_found = re.findall(email_pattern, page_text)

        if emails_found:
            return emails_found[0]  # Return the first match

    except requests.exceptions.RequestException as e:
        # This catches network errors (timeout, connection refused, etc.)
        print(f"    Network error for {url}: {e}")

    return ""  # No email found


# ─── STEP 3: Save data to a CSV file ──────────────────────────────────────────

def save_to_csv(members, filename):
    """
    Saves the list of member dictionaries to a CSV file.
    """
    if not members:
        print("No data to save.")
        return

    # Define the column headers for our CSV
    fieldnames = ["membership_num", "name", "company", "email", "detail_url"]

    with open(filename, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()       # Write the column names row
        writer.writerows(members)  # Write all data rows

    print(f"\nData saved to: {filename}")


# ─── MAIN PROGRAM ─────────────────────────────────────────────────────────────

def main():
    # Step 1: Get the list of all members
    members = get_member_list()

    if not members:
        print("No members found. Exiting.")
        return

    print(f"\nTotal members found: {len(members)}")

    # Limit to 10 members if we're just testing
    if not SCRAPE_ALL:
        members = members[:10]
        print(f"TEST MODE: Only scraping the first {len(members)} members.")
        print("To scrape all, set SCRAPE_ALL = True at the top of the script.\n")

    # Step 2: Visit each member's detail page to look for an email
    for i, member in enumerate(members):
        print(f"[{i+1}/{len(members)}] Checking: {member['name']} | {member['company']}")

        email = find_email_on_page(member["detail_url"])

        if email:
            print(f"    Found email: {email}")
        else:
            print(f"    No email found (may require login or not listed)")

        member["email"] = email

        # Wait between requests so we don't overload the server
        time.sleep(DELAY_SECONDS)

    # Step 3: Save everything to a CSV file
    save_to_csv(members, OUTPUT_FILE)

    # Print a quick summary in the terminal
    print("\n─── SUMMARY ───────────────────────────────")
    print(f"{'#':<4} {'Name':<30} {'Company':<35} {'Email'}")
    print("─" * 90)
    for i, m in enumerate(members, 1):
        email_display = m["email"] if m["email"] else "(none found)"
        print(f"{i:<4} {m['name']:<30} {m['company']:<35} {email_display}")


# Run the main function when this script is executed directly
if __name__ == "__main__":
    main()