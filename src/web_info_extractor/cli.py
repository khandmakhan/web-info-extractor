import sys

from requests import RequestException

from .extractor import WebInfoExtractor


def main() -> int:
    try:
        url = input("Enter a webpage URL: ").strip()
        page = WebInfoExtractor().extract(url)
    except EOFError:
        print("No URL provided.", file=sys.stderr)
        return 1
    except RequestException as error:
        print(f"Could not retrieve the page: {error}", file=sys.stderr)
        return 1

    print(f"Title: {page.title}")
    print(f"Unique links: {page.link_count}")
    for link in page.links:
        print(link)
    return 0
