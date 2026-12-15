"""
Favicon Downloader

This script fetches the favicon (website icon) for a given URL.
It attempts to find the favicon link from the website's HTML header.
If no link is found, it falls back to checking the standard '/favicon.ico' path.

Dependencies:
    None (uses Python standard library: urllib, html.parser)
"""

from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError


class FaviconHTMLParser(HTMLParser):
    """HTML Parser to find the <link> tag associated with a favicon."""
    
    def __init__(self):
        super().__init__()
        self.favicon_url = None

    def handle_starttag(self, tag, attrs):
        # We only care about <link> tags
        if tag.lower() == 'link' and not self.favicon_url:
            attr_dict = dict(attrs)
            rel = attr_dict.get('rel', '').lower()
            
            # Match 'icon', 'shortcut icon', 'apple-touch-icon', etc.
            if 'icon' in rel:
                href = attr_dict.get('href')
                if href:
                    self.favicon_url = href


def get_favicon_url(website_url):
    """
    Attempts to extract the favicon URL from the webpage HTML.
    Falls back to /favicon.ico if none is specified in the HTML.
    """
    # Ensure the URL has a scheme (http:// or https://)
    if not website_url.startswith(('http://', 'https://')):
        website_url = 'https://' + website_url

    print(f"Searching for favicon on: {website_url}")

    # Step 1: Try to scrape the favicon link from the HTML header
    try:
        req = Request(
            website_url, 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        )
        with urlopen(req, timeout=10) as response:
            html_content = response.read().decode('utf-8', errors='ignore')
            
            parser = FaviconHTMLParser()
            parser.feed(html_content)
            
            if parser.favicon_url:
                # Resolve relative URLs (e.g., '/images/icon.ico' -> 'https://example.com/images/icon.ico')
                return urljoin(website_url, parser.favicon_url)
                
    except (URLError, HTTPError, Exception as e:
        print(f"Note: Could not parse HTML header ({e}). Trying fallback path...")

    # Step 2: Fallback to standard root favicon.ico
    parsed_url = urlparse(website_url)
    fallback_url = f"{parsed_url.scheme}://{parsed_url.netloc}/favicon.ico"
    return fallback_url


def download_favicon(website_url, output_filename="favicon.ico"):
    """
    Downloads the favicon for the given website and saves it locally.
    """
    favicon_url = get_favicon_url(website_url)
    print(f"Found favicon URL: {favicon_url}")

    try:
        req = Request(
            favicon_url, 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        )
        with urlopen(req, timeout=10) as response:
            image_data = response.read()
            
            with open(output_filename, 'wb') as f:
                f.write(image_data)
                
            print(f"Success! Favicon saved as '{output_filename}'")
            return True
            
    except HTTPError as e:
        print(f"Failed to download favicon. Server returned HTTP error: {e.code}")
    except URLError as e:
        print(f"Failed to reach the server: {e.reason}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        
    return False


if __name__ == "__main__":
    # Example usage
    target_website = "https://www.python.org"
    output_file = "python_favicon.ico"
    
    download_favicon(target_website, output_file)
