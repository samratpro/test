import urllib3
import time
import random
from http.cookiejar import CookieJar

# Initialize a CookieJar to handle cookies
cookie_jar = CookieJar()

# Define a list of User-Agent strings
user_agents = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    # Add more user agents as needed
]

# Create a PoolManager instance
http = urllib3.PoolManager()

# Define the URL to visit
url = 'https://www.fansale.de/tickets/all/taylor-swift/448410/17229936'

# Randomly select a User-Agent string
headers = {
    'User-Agent': random.choice(user_agents),
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Referer': 'https://www.google.com/',
    'Connection': 'keep-alive',
    # Add more headers as needed
}

# Make the request with the custom headers
response = http.request('GET', url, headers=headers)

# Print response data or perform other actions
print(response.data.decode('utf-8'))