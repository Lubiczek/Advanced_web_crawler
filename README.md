# ️ Website Crawler

A Python-based recursive web crawler that searches for specific strings across an entire website — including all its subpages. Built as a practical investigation/research tool for when `Ctrl+F` on a single page simply isn't enough.

---

##  What It Does

When you need to find a specific word or phrase across a website with many subpages, manually opening each one is tedious. This crawler automates the whole process:

1. Takes a **starting URL** and a **search string** as input
2. Scans the page for all occurrences of the string
3. Extracts all internal links (subpages) from that page
4. **Recursively** visits each subpage and repeats the process
5. Saves every match (URL + matched text) to a `results.txt` file

---

##  Screenshots

### Crawled subpage URLs discovered from the main page
![List of discovered subpage URLs](SGH__websites.png)

### Program running — user input and live crawl status
![Program running in terminal](SGH_main_page.png)

### Sample results saved to results.txt
![Results file with matched strings](sgh_results.png)

### Crawler moving to the next subpage
![Crawler navigating subsites](subsite_scan.png)

---

##  Getting Started

### Prerequisites

Install the required libraries:

```bash
pip install requests beautifulsoup4
```

### Running the crawler

```bash
python scanner.py
```

You will be prompted for:
- **URL** — the starting website (e.g. `https://www.example.com/`)
- **Search string** — the word or phrase to look for (e.g. `SGH`)

---

## ⚙️ How It Works

```
Main URL entered
     │
     ▼
Scan main page for target string ──► Save matches to results.txt
     │
     ▼
Extract all <a href> links from page
     │
     ▼
For each subpage (not yet visited):
     │
     ├──► Scan for target string ──► Save matches to results.txt
     │
     └──► Extract sub-links ──► Recurse...
```

### Recursion logic

The function `chck_sub_plus_scan(current_website)`:
1. Requests the current page and parses it with BeautifulSoup
2. Collects all `<a href>` links, normalizing relative paths by prepending the base URL
3. Calls `searching_for_string()` on the current page to find and log matches
4. Marks the page as visited (stored in `tab_of_websites_crawled`)
5. Recursively calls itself for each unvisited subpage link

---

## Output

All results are written to **`results.txt`** in the following format:

```
https://www.example.com/: Matched text found on page
https://www.example.com/about: Another matched string
```

---

## ️ Tech Stack

| Library | Purpose |
|---|---|
| `requests` | Fetching page content via HTTP |
| `BeautifulSoup4` | Parsing HTML and extracting text/links |
| `re` | Regex-based string matching within page content |

---

## Known Limitations & Potential Improvements

- **URL normalization is basic** — links that already start with `http` may get incorrectly prefixed with the base URL (the current check only looks for `'h'` as the first character)
- **No depth limit** — on large sites the recursion can go very deep; adding a `max_depth` parameter would help
- **No rate limiting** — adding `time.sleep()` between requests would be more polite to servers
- **External links** are currently followed; filtering to stay within the same domain would make crawls more predictable
- **Error handling** — adding `try/except` around requests would make the crawler more robust against 404s or timeouts

---

## Motivation

> *"Generally when we open a normal website to look for a certain word we use Ctrl+F. That works miraculously as long as we only need to check one site. However, what if a page has several subsites?"*

This project was built to solve exactly that — a practical tool for investigation and research across multi-page websites.

---

## License

This project is open source and free to use.
