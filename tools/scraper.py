import requests

from bs4 import BeautifulSoup

def extract_text(url):
    try:
        html = requests.get(url, timeout=5).text
        soup = BeautifulSoup(html, "html.parser")
        return " ".jsoin([p.text for p in soup.find_all("p")])[:1500]
    except:
        return ""
