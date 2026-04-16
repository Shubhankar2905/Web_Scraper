import requests
from bs4 import BeautifulSoup
import csv
url = "https://www.amazon.in/Samsung-Slimmest-Enhanced-Nightography-Processor/dp/B0F43VZ4H1/ref=sr_1_5?adgrpid=54381572290&dib=eyJ2IjoiMSJ9.k6IYQqezr691RG11sHfCTwp8EQsYhUrYD85FOgzrhoBFbx7XvcbCqh21MQJX1qY05Tpb25_jg-cbBFGRC_qLg9In_tmXDFY7XevpUxauu2Yr1mxqwz8uFZpqStOhCH00kApnODHqps_8WJbtx_X8ZyauOiSY650lUR_rp3T-z0tINHRvE5oLO0fJe0RA4-5ZXJ_DKpWu5yc17fU_0Ml11eWu4Sx7sVlTarQrESbHeEY.jDnDmrqxJjPg7t06m_mrJmIvp1RI3lNxn-ikkmGDvbg&dib_tag=se&gad_source=1&hvadid=714703482648&hvdev=c&hvexpln=0&hvlocphy=9040235&hvnetw=g&hvocijid=7939962881596382922--&hvqmt=e&hvrand=7939962881596382922&hvtargid=kwd-888242812486&hydadcr=25225_2856608&keywords=samsung%2Bgalaxy%2Bm34&mcid=4f247b1a5b3f363caa490ea8b880abf7&qid=1776325941&sr=8-5&th=1" 

# headers are set to mimic a real browser else amazon blocks the request
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "en-US,en;q=0.9"
}

response = requests.get(url, headers=headers)
print("Status Code:", response.status_code)
soup = BeautifulSoup(response.content, "html.parser")
# print(soup.prettify())  for complete html page


try:
    name = soup.find("span", {"id": "productTitle"}).get_text(strip=True)
except:
    name = "Not found"


try:
    price = soup.find("span", {"class": "a-price-whole"}).get_text(strip=True)
except:
    price = "Not found"

try:
    desc = soup.find("div", {"id": "feature-bullets"}).get_text(strip=True)
except:
    desc = "Not found"


reviews = []
review_blocks = soup.find_all("span", {"data-hook": "review-body"})

for r in review_blocks[:5]:
    reviews.append(r.get_text(strip=True))

ratings = []
rating_blocks = soup.find_all("i", {"data-hook": "review-star-rating"})

for r in rating_blocks[:5]:
    ratings.append(r.get_text(strip=True))

date = []
date_blocks = soup.find_all("span", {"data-hook": "review-date"})

for r in date_blocks[:5]:
    date.append(r.get_text(strip=True))





review_list = soup.find("ul", {"id": "cm-cr-dp-review-list"})
print("Review list : ")
reviewer = []

if review_list:
    reviewer_blocks = review_list.find_all("span", {"class": "a-profile-name"})
    
    for r in reviewer_blocks[:5]:
        reviewer.append(r.get_text(strip=True))
else:
    reviewer = ["Not found"] * 5

print("\n===== PRODUCT DETAILS =====\n")

print("Name:")
print(name)

print("\nPrice:")
print(price)

print("\nDescription:")
print(desc)

print("\n===== REVIEWS =====\n")

for i, review in enumerate(reviews, 1):
    print(f"Review {i}:")
    print(f"Reviewer: {reviewer[i-1]}")
    print()
    print(f"Date: {date[i-1]}")
    print()
    print(f"Rating: {ratings[i-1]}")
    print() 
    print(review)
    print("-" * 50)  


with open("amazon_reviews.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

  
    writer.writerow(["Reviewer", "Date", "Rating", "Review"])

  
    for i in range(len(reviews)):
        writer.writerow([
            reviewer[i] if i < len(reviewer) else "Not found",
            date[i] if i < len(date) else "Not found",
            ratings[i] if i < len(ratings) else "Not found",
            reviews[i]
        ])

print("\nData saved to amazon_reviews.csv")