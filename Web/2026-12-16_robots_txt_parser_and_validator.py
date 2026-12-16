"""
Robots.txt Parser and Validator

This script demonstrates how to fetch, parse, and validate a website's
robots.txt file using Python's built-in urllib.robotparser module. 
It checks whether a specific user-agent is allowed to scrape certain URLs
and parses crawl delays if specified.
"""

import urllib.robotparser
from urllib.parse import urlparse

def analyze_robots_txt(domain: str, user_agent: str, test_urls: list):
    """
    Fetches and parses the robots.txt file for a given domain,
    then tests a list of URLs against the rules for the specified user-agent.
    """
    # Ensure the domain starts with a scheme
    if not domain.startswith("http://") and not domain.startswith("https://"):
        domain = "https://" + domain

    # Construct the full robots.txt URL
    robots_url = domain.rstrip("/") + "/robots.txt"
    print(f"Fetching robots.txt from: {robots_url}\n")

    # Initialize the RobotFileParser
    rp = urllib.robotparser.RobotFileParser()
    rp.set_url(robots_url)

    try:
        # Read the robots.txt file from the web
        rp.read()
    except Exception as e:
        print(f"Error fetching robots.txt: {e}")
        return

    # Check for a Crawl-Delay directive (if supported by the parser)
    crawl_delay = rp.crawl_delay(user_agent)
    if crawl_delay:
        print(f"Crawl-Delay specified for '{user_agent}': {crawl_delay} seconds\n")
    else:
        print(f"No Crawl-Delay specified for '{user_agent}'.\n")

    # Validate the test URLs against the parser rules
    print(f"Validating URLs for User-Agent: '{user_agent}'\n" + "-" * 50)
    
    for url in test_urls:
        # can_fetch returns True if the user agent is allowed to access the URL
        is_allowed = rp.can_fetch(user_agent, url)
        
        status = "ALLOWED" if is_allowed else "BLOCKED"
        print(f"[{status}] {url}")

    print("-" * 50)


if __name__ == "__main__":
    # Example target website
    target_domain = "example.com"

    # Define the user agent we are simulating (e.g., a custom web scraper)
    my_user_agent = "MyPythonBot"

    # A list of paths/URLs on the domain to test
    urls_to_test = [
        "https://example.com/",
        "https://example.com/index.html",
        "https://example.com/private/",
        "https://example.com/private/secret-page.html",
        "https://example.com/temp/data.csv"
    ]

    # Run the analyzer
    analyze_robots_txt(target_domain, my_user_agent, urls_to_test)
