import requests

from .parser import PageInfo, parse_html


class WebInfoExtractor:
    def __init__(self, timeout: float = 10.0) -> None:
        self.timeout = timeout

    def fetch(self, url: str) -> requests.Response:
        response = requests.get(url, timeout=self.timeout)
        response.raise_for_status()
        return response

    def extract(self, url: str) -> PageInfo:
        response = self.fetch(url)
        return parse_html(response.content, response.url)
