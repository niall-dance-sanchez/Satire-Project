
from requests import get
from bs4 import BeautifulSoup


URL = "https://theonion.com/"

if __name__ == "__main__":
    page = get(URL)
    soup = BeautifulSoup(page.content, "html.parser")

    stories = soup.find_all(
        'h3', class_="has-link-color is-style-scale-2 wp-elements-ae2e89be284364c9967caced06ab3cc0 wp-block-post-title has-text-color has-primary-2-color has-echo-font-size has-rocky-condensed-font-family")

    for s in stories:
        headline = s.find("a")
        print(headline.get_text())
