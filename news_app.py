import os
import requests
from dotenv import load_dotenv

# Read the secret key from the .env file
load_dotenv()
api_key = os.getenv("NEWS_API_KEY")

url = "https://newsapi.org/v2/top-headlines?country=us&category=technology&pageSize=5"

if not api_key:
    print("API key not found. Check your .env file.")
else:
    try:
        # Send the key privately in a header, not in the address
        response = requests.get(url, headers={"X-Api-Key": api_key}, timeout=10)
        response.raise_for_status()
        data = response.json()

        print("Top Technology Headlines (US)")
        for number, article in enumerate(data["articles"], start=1):
            print(f"{number}. {article['title']}")

    except requests.exceptions.RequestException as error:
        print("Could not get the news:", error)