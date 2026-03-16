import requests
from bs4 import BeautifulSoup
import pandas as pd

search = input("Enter job category: ")
url = f"https://wuzzuf.net/search/jobs/?q={search}"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

jobs = soup.find_all("div", class_="css-pkv5jc")


titles = []
companies = []
locations = []
skills_list = []


for job in jobs:
    title = job.find("h2", class_="css-193uk2c").text
    company = job.find("a", class_="css-ipsyv7").text
    location = job.find("span", class_="css-16x61xq").text
    skills = job.find("a", class_="css-o171kl").text
    
    print("Title: ", title)
    print("Company: ", company)
    print("Location: ", location)
    print("Skills: ", skills)
    print("-" * 40)
    
    titles.append(title)
    companies.append(company)
    locations.append(location)
    skills_list.append(skills)
    
    

data = {
    
    "Job Title": titles,
    "Company": companies,
    "Location": locations,
    "Skills": skills_list
    
}   


df = pd.DataFrame(data)

df.to_excel("jobs.xlsx", index=False)
print("Data Exported to jobs.xlsx")
    