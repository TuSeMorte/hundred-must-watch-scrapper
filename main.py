import requests
from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

response = requests.get(URL)
response.raise_for_status()
soup = BeautifulSoup(response.text, "html.parser")
# print(soup.prettify())
titles =  [titles.getText() for titles in soup.find_all(class_="title", name="h3")]
# one_to_one_hundred = list(reversed(titles))
# or
one_to_one_hundred = titles[::-1]
print(one_to_one_hundred)

with open("movies.txt", "w") as f:
    for title in one_to_one_hundred:
        f.write(title + "\n")

# Write your code below this line 👇


