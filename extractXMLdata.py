import urllib.request
import xml.etree.ElementTree as ET

# URL of the web page containing XML data
url = "https://py4e-data.dr-chuck.net/comments_2351289.xml"

# Retrieve the XML data as raw bytes
xml = urllib.request.urlopen(url).read()

# Parse the XML into a structured tree
tree = ET.fromstring(xml)

# Find all <comment> elements inside <comments>
comments = tree.findall("comments/comment")

sum=0
# Loop through each comment
for comment in comments:
    name = comment.find("name").text
    count = comment.find("count").text
    sum+=int(count)
print(sum)