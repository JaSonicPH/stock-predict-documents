from bs4 import BeautifulSoup
import requests
archive = "https://www.bworldonline.com/markets/"
links = []

with open("contents.txt", "w") as file:
    pass #clears the text file...

for i in range(1, 51, 1):
    if i==1:
        currPage = BeautifulSoup(requests.get(archive).text, "html.parser")
    else:
        currPage = BeautifulSoup(requests.get(archive+"page/"+str(i)+"/").text, "html.parser")
    source = currPage.find_all("h3", class_="entry-title td-module-title")
    for i in source:
        anchor = i.find("a")
        text = anchor.get("href")
        links.append(text)

for i in links:
    currPage = BeautifulSoup(requests.get(i).text, "html.parser")
    title = currPage.find("h1", class_="entry-title").get_text()
    time = currPage.find("time", class_="entry-date updated td-module-date").get_text()
    article = currPage.find("div", class_="td-post-content td-pb-padding-side").get_text(separator=" ")
    with open("contents.txt", "a") as file:
            file.write(i+"\n")
            file.write(time+"\n")
            file.write(title+ article+"\n\n")



"""docu = res.findAll("h3")
for h3 in docu:
    anchor = h3.find("a")  # Finds the first <a> tag
    if anchor:
        print(anchor.get("id").replace("-", " "))  # Prints the <a> tag
with open("INQUIRER.net Archives _ Inquirer Business.html", "r") as f:
    doc = BeautifulSoup(f, "html.parser")
print(doc.prettify())"""