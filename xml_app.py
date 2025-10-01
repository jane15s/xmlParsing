import requests
from bs4 import BeautifulSoup

xml_url = "https://scipost.org/atom/publications/comp-ai"
xml_content = requests.get(xml_url).text
soup = BeautifulSoup(xml_content,"lxml-xml")

with open("result.txt", "r") as file:
    list_for_data = file.read().splitlines()

for entry in soup.find_all('entry'):
    title = entry.find("title").text.strip()
    link = entry.find("link")["href"]
    if title not in list_for_data:
        article_url = requests.get(link).text
        more_soup = BeautifulSoup(article_url, "lxml")
        abstract_tag = more_soup.find("p", class_="abstract")
        if abstract_tag:
            true_summary = abstract_tag.text.strip()
        else:
            true_summary = None

    # summary_tag = entry.find("summary")
    # if entry.find("summary"):
    #     summary = summary_tag.text.strip()
    # else:
    #     summary = None

        with open("result.txt", "a") as file:
            file.write(f"title: {title}\nlink: {link}\ntrue_summary: {true_summary}\n\n")
        list_for_data.append(title)

