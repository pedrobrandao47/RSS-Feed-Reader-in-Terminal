# Requests + ElementTree

import requests
import xml.etree.ElementTree as ET

NAMESPACE = {"dc": "http://purl.org/dc/elements/1.1/"}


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
            response_url = requests.get(url, timeout=10)
            response_url.raise_for_status()
        except requests.exceptions.ConnectionError:
            print("Connection error: couldn't connect.")
            continue
        except requests.exceptions.Timeout:
            print("Request timeout.")
            continue
        except requests.exceptions.HTTPError:
            print("Server responded with an error.")
            continue

        try:
            root = ET.fromstring(response_url.text)
            channel = root.find("channel")
            items = channel.findall("item")
            if items:
                for item in items:
                    title = item.find("title").text
                    link = item.find("link").text
                    description = item.find("description").text
                    print(
                        f"\n{len(title) * '-'}\n{title}\n{description}\n{link}\n{len(title) * '-'}"
                    )
            else:
                print("XML Parsing - OK. There's no content in it.")
        except ET.ParseError:
            print(
                "Server returned code 200 - OK, but bad format XML or there's nothing."
            )
            continue


if __name__ == "__main__":
    main()
