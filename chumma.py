# Import libraries
import requests
from bs4 import BeautifulSoup


# Step 1: Set up the URL and headers
url = "https://www.amazon.co.uk/Grupo-Erik-Ceramic-Potter-Merchandise/dp/B0DKP74DZ9?pd_rd_w=NnnVP&content-id=amzn1.sym.28964a13-e61f-44cc-ac81-e1e9440539fe&pf_rd_p=28964a13-e61f-44cc-ac81-e1e9440539fe&pf_rd_r=5JGM32Z5B123E770REJ8&pd_rd_wg=y6tG7&pd_rd_r=a443ab6c-78ff-45ec-bd1d-2d9e9d71ac06&pd_rd_i=B0DKP74DZ9&ref_=UK_Under25_xmas_B0DKP74DZ9&th=1"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}

# Step 2: Send GET request with headers
response = requests.get(url, headers=headers)

# Check if the request was successful
if response.status_code == 200:
    # Step 3: Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    div_with_class = soup.find("div", id="titleSection")

    # print("soup", soup)  
    print(div_with_class.text)

    print("\n🔍 Searching for all links on the page...")
    
    print("\n✅ Data saved to 'scraped_links.csv'")
else:
    print("❌ Failed to retrieve webpage. Status code:", response.status_code)


# 