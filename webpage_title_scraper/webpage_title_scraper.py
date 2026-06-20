import requests
from bs4 import BeautifulSoup
url = "https://www.python.org"
response = requests.get(url)
html_content = response.text
soup = BeautifulSoup(html_content, "html.parser")
title = soup.title.string
with open("title.txt", "w", encoding="utf-8") as file:
    file.write(title)
print("Title saved successfully!")