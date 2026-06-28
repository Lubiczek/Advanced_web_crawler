import requests
from bs4 import BeautifulSoup
import re

url = input("What website you want to crawl?\n")
destination = input(str("What should i look for?\n"))
r = requests.get(url)
soup = BeautifulSoup(r.content, "html.parser")
tab_of_websites_crawled = []

def searching_for_string(url):
    requ = requests.get(url)
    soupa = BeautifulSoup(requ.content, "html.parser")
    print(f"Searchig....")
    with open("results.txt", "a", encoding="utf-8") as final_resu:
        for div in soup.find_all(string=re.compile(destination)):
            print("Crawler found something..\n")
            final_resu.write(f"{url}: {str(div)}\n")



def chck_sub_plus_scan(current_website):
    tab_of_links = [] #table for the subsites
    print(f"I am currently at: {current_website}\n")
    #-----------------------setting destiation
    requ = requests.get(current_website)
    soupa = BeautifulSoup(requ.content, "html.parser")

    #---------------------- LIST OF HTTPS'S SUBSITES
    for subsites in soupa.find_all("a"):
        tab_of_links.append(subsites.get("href"))

    #-------------------------repairing the url's
    n = len(tab_of_links)
    for number in range(n):
        if tab_of_links[number] != 'h':
            tab_of_links[number] = str(url) + str(tab_of_links[number])
    print(tab_of_links)
    #-------------------------------------Searching for the specific string
    searching_for_string(current_website)
    tab_of_websites_crawled.append(current_website)
    for subhttps in tab_of_links:
        if subhttps in tab_of_websites_crawled:
            continue
        else:
            # print(f"{subhttps} from table..")
            chck_sub_plus_scan(subhttps)


#------------------ CRAWL OF MAIN HTTP PAGE --------------------------------
print(f"Checking site: {url}...\n")
with open("results.txt", "w", encoding="utf-8") as final_file:
    searching_for_string(url)
print("Main page crawling, succeeded...\n")


chck_sub_plus_scan(url)


print("Crawling of all the websites is done...\n")