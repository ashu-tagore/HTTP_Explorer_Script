"""
HTTP Explorer - A tool to understand web requests and responses
This script demonstrates what happens when you make web requests,
showing you exactly what Django will handle for you later.
"""

import requests
import json
import time
from urllib.parse import urlparse
import socket

class HTTPExplorer:
    def __init__(self):
        # I'm tracking timing for each step
        self.session = requests.Session()
        # I'm adding a custom User-Agent so we can see it in headers
        self.session.headers.update({
            'User-Agent': 'HTTPExplorer/1.0 (Learning Tool)'
        })

    def explore_url(self, url):
        """Main method to explore a URL step by step"""
        print("=" * 60)
        print(f"EXPLORING: {url}")
        print("=" * 60)

        # Step 1: URL Parsing
        self.step1_url_parsing(url)

        # Step 2: DNS Lookup (I'm simulating this)
        self.step2_dns_lookup(url)

        # Steps 3-8: Making the actual request
        self.step3to8_http_request(url)

    def step1_url_parsing(self, url):
        """Step 1: Showing how URL parsing works"""
        print("\nSTEP 1: URL PARSING")
        print("-" * 30)

        parsed = urlparse(url)

        print(f"Original URL: {url}")
        print(f"Scheme (protocol): {parsed.scheme or 'http (default)'}")
        print(f"Domain (netloc): {parsed.netloc}")
        print(f"Port: {parsed.port or '80 (http) / 443 (https) default'}")
        print(f"Path: {parsed.path or '/ (default)'}")
        print(f"Query: {parsed.query or 'none'}")

        # I'm showing what browser actually requests
        if not parsed.scheme:
            full_url = f"http://{url}"
        else:
            full_url = url

        print(f"Full URL browser uses: {full_url}")

    def step2_dns_lookup(self, url):
        """Step 2: DNS Resolution"""
        print("\nSTEP 2: DNS LOOKUP")
        print("-" * 30)

        try:
            parsed = urlparse(url if url.startswith('http') else f'http://{url}')
            domain = parsed.netloc

            print(f"Looking up IP address for: {domain}")

            # I'm getting IP address
            start_time = time.time()
            ip_address = socket.gethostbyname(domain)
            dns_time = time.time() - start_time

            print(f"DNS Resolution successful!")
            print(f"   {domain} -> {ip_address}")
            print(f"   DNS lookup took: {dns_time:.3f} seconds")

        except socket.gaierror as e:
            print(f"DNS lookup failed: {e}")
        except Exception as e:
            print(f"Error during DNS lookup: {e}")

    def step3to8_http_request(self, url):
        """Steps 3-8: The actual HTTP request and response"""
        print("\nSTEPS 3-8: HTTP REQUEST & RESPONSE")
        print("-" * 40)

        try:
            # I'm ensuring URL has protocol
            if not url.startswith('http'):
                url = f'http://{url}'

            print(f"Making HTTP request to: {url}")

            # I'm making the request and timing it
            start_time = time.time()
            response = self.session.get(url, timeout=10)
            total_time = time.time() - start_time

            print(f"Request completed in {total_time:.3f} seconds")

            # I'm showing the request we sent
            self.show_request_details(response.request)

            # I'm showing the response we got back
            self.show_response_details(response)

        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")

    def show_request_details(self, request):
        """Showing what we sent to the server (Step 5)"""
        print("\nREQUEST WE SENT (Step 5):")
        print("-" * 35)

        print(f"Method: {request.method}")
        print(f"URL: {request.url}")
        print(f"HTTP Version: HTTP/1.1 (handled by requests library)")

        print("\nHeaders we sent:")
        for name, value in request.headers.items():
            print(f"  {name}: {value}")

        if request.body:
            print(f"\nBody: {request.body}")
        else:
            print("\nBody: (none - this is a GET request)")

    def show_response_details(self, response):
        """Showing what the server sent back (Step 7)"""
        print("\nRESPONSE WE RECEIVED (Step 7):")
        print("-" * 40)

        # Status line
        print(f"Status: {response.status_code} {response.reason}")

        # Response headers
        print("\nResponse Headers:")
        for name, value in response.headers.items():
            print(f"  {name}: {value}")

        # Response body preview
        content_type = response.headers.get('content-type', '')
        print(f"\nContent Type: {content_type}")
        print(f"Content Length: {len(response.content)} bytes")

        # I'm showing preview of content
        if 'text/html' in content_type:
            self.show_html_preview(response.text)
        elif 'application/json' in content_type:
            self.show_json_preview(response.text)
        else:
            print(f"Content preview: {response.text[:200]}...")

    def show_html_preview(self, html):
        """Showing a preview of HTML content"""
        print("\nHTML CONTENT PREVIEW:")
        print("-" * 30)

        # I'm extracting title if present
        import re
        title_match = re.search(r'<title>(.*?)</title>', html, re.IGNORECASE)
        if title_match:
            print(f"Page Title: {title_match.group(1)}")

        # Showing first few lines of HTML
        lines = html.split('\n')[:10]
        for i, line in enumerate(lines, 1):
            if line.strip():
                print(f"  {i:2d}: {line[:80]}")

        if len(html.split('\n')) > 10:
            print("  ... (truncated)")

    def show_json_preview(self, json_text):
        """Showing a preview of JSON content"""
        print("\nJSON CONTENT PREVIEW:")
        print("-" * 30)

        try:
            data = json.loads(json_text)
            print(json.dumps(data, indent=2)[:500])
            if len(json_text) > 500:
                print("... (truncated)")
        except json.JSONDecodeError:
            print("Invalid JSON format")

    def compare_sites(self, urls):
        """Comparing responses from multiple sites"""
        print("\n" + "=" * 60)
        print("COMPARING MULTIPLE SITES")
        print("=" * 60)

        for url in urls:
            print(f"\nTesting: {url}")
            try:
                if not url.startswith('http'):
                    url = f'http://{url}'

                start_time = time.time()
                response = self.session.head(url, timeout=5)  # HEAD request is faster
                response_time = time.time() - start_time

                print(f"   Status: {response.status_code}")
                print(f"   Server: {response.headers.get('Server', 'Unknown')}")
                print(f"   Response time: {response_time:.3f}s")
                print(f"   Content-Type: {response.headers.get('Content-Type', 'Unknown')}")

            except Exception as e:
                print(f"   Failed: {e}")


def main():
    explorer = HTTPExplorer()

    print("Welcome to HTTP Explorer!")
    print("This tool will show you exactly what happens during web requests.")
    print("Understanding this will make Django much clearer!")

    while True:
        print("\n" + "=" * 60)
        print("Choose an option:")
        print("1. Explore a single URL in detail")
        print("2. Compare multiple sites")
        print("3. Test some common sites")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == '1':
            url = input("Enter URL to explore: ").strip()
            if url:
                explorer.explore_url(url)

        elif choice == '2':
            print("Enter URLs to compare (one per line, empty line to finish):")
            urls = []
            while True:
                url = input().strip()
                if not url:
                    break
                urls.append(url)

            if urls:
                explorer.compare_sites(urls)

        elif choice == '3':
            test_sites = [
                'httpbin.org/get',  # Great for seeing request details
                'jsonplaceholder.typicode.com/posts/1',  # JSON API
                'example.com',  # Simple HTML
                'httpbin.org/status/404',  # Error response
            ]
            print("Testing common sites to show different response types...")
            explorer.compare_sites(test_sites)

        elif choice == '4':
            print("Happy coding! Now you understand what Django handles for you.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
