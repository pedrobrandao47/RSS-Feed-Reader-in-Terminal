# urllib + Feedparser

import feedparser
from urllib.request import urlopen
from urllib.error import HTTPError, URLError


def main():
    urls = []
    print("Input a RSS Feed URLs to start. One at a time.")
    while True:
        url_input = input("User URL(s) > ")
        if not url_input:
            break
        else:
            urls.append(url_input)

    print("Processing URL(s).")
    for url in urls:
        print(f"\n{len(url) * '#'}\nActual: {url}\n{len(url) * '#'}")
        try:
            response = urlopen(url, timeout=10)
        except HTTPError as erro:
            print(f"HTTP Error. {erro.code}")
            continue
        except URLError as erro:
            print(f"URL Error. {erro.reason}")
            continue

        xml_text = response.read().decode("utf-8")

        feed = feedparser.parse(xml_text)
        if feed.bozo == 0:
            items = feed.entries
            if items:
                for entrie in feed.entries:
                    title = entrie.title
                    link = entrie.link
                    description = entrie.description
                    print(
                        f"\n{len(title) * '-'}\n{title}\n{description}\n{link}\n{len(title) * '-'}"
                    )
            else:
                print("XML Parsing - OK. There's no content in it.")
        else:
            print(
                f"Mal-formed XML or not valid RSS Feed URL (not XML). Bozo = 1. {feed.bozo_exception}"
            )


if __name__ == "__main__":
    main()
