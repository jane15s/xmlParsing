import requests
from bs4 import BeautifulSoup

xml_url = "https://scipost.org/atom/publications/comp-ai"
xml_content = requests.get(xml_url).text
soup = BeautifulSoup(xml_content, "lxml-xml")

with open("result.txt", "r") as file:
    list_for_data = file.read().splitlines()

for entry in soup.find_all('entry'):
    title = entry.find("title").text.strip()
    link = entry.find("link")["href"]
    summary_tag = entry.find("summary")
    if entry.find("summary"):
        summary = summary_tag.text.strip()
    else:
        summary = None

    if title not in list_for_data:
        with open("result.txt", "a") as file:
            file.write(title + "\n" + link + "\n" + summary + "\n\n")

