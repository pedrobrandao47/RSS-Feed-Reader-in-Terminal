# RSS Reader in Terminal

A small terminal-based RSS feed reader, implemented as four progressive versions to compare HTTP client and XML/feed parsing strategies in Python.

You paste one or more feed URLs, and the script fetches, parses, and prints each entry's title, description, and link.

## Versions

| Version | HTTP Client | Parser | Notes |
|---|---|---|---|
| [v1.0](RssReaderInTerminal-v1.0.py) | `requests` | `xml.etree.ElementTree` | Manual XML traversal (`channel` → `item`), explicit `requests` exception handling. |
| [v1.1](RssReaderInTerminal-v1.1.py) | `requests` | `xml.etree.ElementTree` | Manual XML traversal (`channel` → `item`), explicit `requests` exception handling, capable of handling as many RSS URLs as the user inputs. |
| [v2.0](RssReaderInTerminal-v2.0.py) | `urllib.request` | `xml.etree.ElementTree` | Same parsing logic as v1, swaps `requests` for stdlib-only `urlopen`. |
| [v2.1](RssReaderInTerminal-v2.1.py) | `urllib.request` | `xml.etree.ElementTree` | Same parsing logic as v1, swaps `requests` for stdlib-only `urlopen`, capable of handling as many RSS URLs as the user inputs. |
| [v3.0](RssReaderInTerminal-v3.0.py) | `urllib.request` | `feedparser` | Replaces manual ElementTree traversal with `feedparser`, using `feed.bozo` for malformed-feed detection instead of `try/except ParseError`. |
| [v3.1](RssReaderInTerminal-v3.1.py) | `urllib.request` | `feedparser` | Replaces manual ElementTree traversal with `feedparser`, using `feed.bozo` for malformed-feed detection instead of `try/except ParseError`, capable of handling as many RSS URLs as the user inputs. |
| [v4.0](RssReaderInTerminal-v4.0.py) | `requests` | `feedparser` | Combines `requests`' HTTP error handling with `feedparser`'s parsing — the most concise version. |
| [v4.1](RssReaderInTerminal-v4.1.py) | `requests` | `feedparser` | Combines `requests`' HTTP error handling with `feedparser`'s parsing — the most concise version, capable of handling as many RSS URLs as the user inputs. |

The progression isolates two independent decisions — HTTP layer vs. parsing layer — so each version's tradeoffs are easier to see in isolation:

- **`requests` vs `urllib`**: `requests` gives cleaner exception types (`ConnectionError`, `Timeout`, `HTTPError`) and handles encoding automatically; `urllib` avoids the external dependency at the cost of more verbose error handling (`HTTPError`/`URLError`, manual `.decode()`).
- **`ElementTree` vs `feedparser`**: `ElementTree` requires knowing the RSS structure (`channel`/`item`) and doesn't handle Atom feeds or namespace quirks; `feedparser` normalizes RSS/Atom differences and exposes a `bozo` flag for malformed feeds, at the cost of an extra dependency and less control over the raw XML.

## Usage

```bash
pip install requests feedparser
python RssReaderInTerminal-v4.py
```
[!IMPORTANT]
**Scripts v.0 prompts for one URL at a time:**

```
Input one or more RSS Feed URL(s) to start. One at a time.
User URL(s) > https://example.com/feed.xml
User URL(s) >
```

Press Enter on an empty line to stop adding URLs and start processing.

[!IMPORTANT]
**Scripts v.1 prompts for as many URL as the user wants, separated by comma (','), in one line:**

```
Input one or more RSS Feed URL to start.
User URL(s) > https://example.com/feed.xml,https://example.com/feed.xml,...
```

Press Enter after URL input and the script will start processing the feed.

## Requirements

- Python 3.8+
- `requests` (v1, v4)
- `feedparser` (v3, v4)

v2 and v3 use only the standard library for HTTP, v3 still depends on `feedparser` for parsing.
