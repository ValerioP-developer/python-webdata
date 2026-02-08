# Import urllib to retrieve data from a URL
import urllib.request

# Import BeautifulSoup to parse and navigate HTML content
from bs4 import BeautifulSoup

# URL of the web page containing HTML with <span class="comments">
url = "https://py4e-data.dr-chuck.net/known_by_Kaytie.html"

count=0
while count<7 :

    # Open the URL and read the HTML content (returned as bytes)
    html = urllib.request.urlopen(url).read()
    # Parse the HTML content using BeautifulSoup and the built-in HTML parser
    soup = BeautifulSoup(html, "html.parser")
    # Find all <li> tags
    list_items = soup.find_all("li")

    i = 1                     # internal counter (not used as item)
    item = list_items[i]      # first item
    stop=18
    while i <= stop:
        #stop condition 
        if i==stop-1 :
            tag = item.find("a")
            link = tag.get("href")
            print(tag.text)
            url=link
            break

        # Move to next item
        i += 1
        item = list_items[i]
    #final name condition
    if count ==stop:
        print("final name ", tag.text)

    count+=1
