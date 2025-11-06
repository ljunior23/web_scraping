# Wikipedia Scraper

Small Python script that fetches a Wikipedia article and extracts basic information: title, summary (first meaningful paragraph), headings, and a few related internal links.

## Files

- `web_scraping.py` — main script. Prompts for a topic (e.g. "Python (programming language)") and prints article details.

## Requirements

- Python 3.8+
- requests
- beautifulsoup4

Install dependencies (recommended to use a virtual environment):

PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -U pip
pip install requests beautifulsoup4
```

Command Prompt / bash:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install requests beautifulsoup4
```

## How to run

Open a terminal, change to the project folder and run:

PowerShell (handles spaces safely):

```powershell
Set-Location -Path "D:\AI&ML_Project\web scraping"
python .\web_scraping.py
```

Simpler (change directory then run):

```powershell
cd "D:\AI&ML_Project\web scraping"
python web_scraping.py
```

When prompted, enter a topic (examples):

- `Python (programming language)`
- `Machine learning`
- `Web scraping`

## Common issues & troubleshooting

- HTTP 403 (Forbidden) or blocked responses:
  - Wikipedia and some sites block clients that don't provide a browser-like `User-Agent` header. If you get a 403, update the request to include a User-Agent header (the script already sets one by default).
  - Alternatively, use the MediaWiki API (`https://en.wikipedia.org/w/api.php`) to fetch extracts instead of scraping HTML. This is more stable and respectful of site usage.
  - Adding small delays between requests and avoiding aggressive crawling helps avoid being rate-limited.

- If the script prints `No summary found` or `No headings found`: the script searches the article's main content area; some pages (redirects, stubs, or disambiguation pages) won't contain the expected structure.

## Notes & next steps

- For repeated or larger-scale scraping consider using the MediaWiki API rather than HTML scraping.
- Add a `requirements.txt` if you prefer pinned dependencies:

```
requests
beautifulsoup4
```

- If you'd like, I can:
  - Add a `requirements.txt` and a small test harness.
  - Improve the script to fetch via the MediaWiki API as a fallback when direct fetches are blocked.

---

If you want the README to include a short snippet showing how to fix a 403 directly in `web_scraping.py`, tell me and I will add it (or I can reapply the previously proposed robust fetch with API fallback).