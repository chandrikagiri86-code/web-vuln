import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def crawl(url):
    links = set()
    res = requests.get(url)
    soup = BeautifulSoup(res.text, "html.parser")

    for a in soup.find_all("a", href=True):
        links.add(urljoin(url, a["href"]))

    return links

def get_forms(url):
    res = requests.get(url)
    soup = BeautifulSoup(res.text, "html.parser")
    return soup.find_all("form")
