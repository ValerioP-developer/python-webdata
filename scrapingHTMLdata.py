# Import urllib to retrieve data from a URL
import urllib.request

# Import BeautifulSoup to parse and navigate HTML content
from bs4 import BeautifulSoup

# URL of the web page containing HTML with <span class="comments">
url = "https://py4e-data.dr-chuck.net/comments_2351287.html"

# Open the URL and read the HTML content (returned as bytes)
html = urllib.request.urlopen(url).read()

# Parse the HTML content using BeautifulSoup and the built-in HTML parser
soup = BeautifulSoup(html, "html.parser")

# Find all <span> tags that have the attribute class="comments"
spans = soup.find_all("span", class_="comments")

# Loop through each <span> tag found
sum=0
for span in spans:
    sum+=int(span.text)
#total
print(sum)