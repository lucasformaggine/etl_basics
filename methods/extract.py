import requests
import bs4


class Extractor:
    def __init__(self, user_agent: str | None = None):
        self.user_agent = (
            user_agent
            or "etl-basics/0.1 (+https://example.com; contact: your-email@example.com)"
        )

    def get_html(self, url):
        headers = {"User-Agent": self.user_agent}
        response = requests.get(url, headers=headers)

        return response.text

    def html_to_soup(self, url):
        html = self.get_html(url)
        soup = bs4.BeautifulSoup(html, "html.parser")

        return soup
    
    def get_tags(self, url, tag):
        soup = self.html_to_soup(url)
        tags = soup.find_all(tag)

        return tags
    
