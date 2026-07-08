# requests + feedparser

import requests
import feedparser


def main():
    urls = []
    print(
        "Input as many RSS Feed URLs you want to start. Separate them with a comma (,) and no spaces."
    )
    url_input = input("User URL(s) > ").split(",")
    for url in url_input:
        if url:
            urls.append(url.strip())
        else:
            print(
                f"Invalid URL. Please enter a valid RSS Feed URL.\n\n{len(url) * '#'}\nActual: {url}\n{len(url) * '#'}"
            )

    print("Processing URL(s).")
    for url in urls:
        print(f"\n{len(url) * '#'}\nActual: {url}\n{len(url) * '#'}")
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
        except requests.exceptions.ConnectionError:
            print("Connection error: couldn't connect.")
            continue
        except requests.exceptions.Timeout:
            print("Request timeout.")
            continue
        except requests.exceptions.HTTPError:
            print("Server responded with an error.")
            continue

        feed = feedparser.parse(response.text)
        if feed.bozo == 0:
            items = feed.entries
            if items:
                for entrie in feed.entries:
                    print(
                        f"\n{len(entrie.title) * '-'}\n{entrie.title}\n{entrie.description}\n{entrie.link}\n{len(entrie.title) * '-'}"
                    )
            else:
                print("XML Parsing - OK. There's no content in it.")
        else:
            print(
                f"Mal-formed XML or not valid RSS Feed URL (not XML). Bozo = 1. {feed.bozo_exception}"
            )


if __name__ == "__main__":
    main()
