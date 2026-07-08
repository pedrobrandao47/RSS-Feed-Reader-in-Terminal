# urllib + ElementTree

from urllib.request import urlopen
from urllib.error import HTTPError, URLError
import xml.etree.ElementTree as ET


def main():
    urls = []
    print("Input a RSS Feed URL(s) to start. One at a time.")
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
            response = urlopen(url, timeout=15)
        except HTTPError as erro:
            print(f"HTTP Error. {erro.code}")
            continue
        except URLError as erro:
            print(f"URL Error. {erro.reason}")
            continue

        xml_text = response.read().decode("utf-8")
        try:
            root = ET.fromstring(xml_text)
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
