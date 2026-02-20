"""
Wikipedia: Highest Grossing Films Data Scrape

I want to create multiple scripts to scrape multiple sites (i.e. Amazon, Reddit, Stock sites, AO3, potentially more down the line for
specific types of data I am looking to aggregate and analyze). The structure of the requests is the same, but most likely due 
to the unique formatting of each website, I'd have to customize the parsing of the data.  

This Python script is meant to specifically scrape Wikipedia's webpage on the highest-grossing films in USD. There are a lot of similarities in structure to Wikipedia pages, but I still need to tweak extracting data from an Actor's dedicated page vs. 
a film's dedicated page vs. something completely random like cats.

I use Python's request library to make an HTTP GET request to the specified Wikipedia page with the appropriate Headers fields. I parse through the data using BeautifulSoup.

Potentially update to just pinging an API and withdrawing the data that way, but this is specifically an exercise for myself to be able ping a webpage, scan through the document/information, parse it, and extract the data needed assuming there is no API available.

STEPS:

X 1) Make an HTTP GET request to Wikipedia
    X Extract data from webpage
1) Stick data into database
    X Write it into a txt file for right now
    * Aim to update pipeline to stick it into a database, have backend setup (either python or java) to
    setup endpoints that the frontend can call to populate a UI interface with the data
    * Use python for one project, java for another to setup backend (Good just to be able to test knowledge
    and see that you can replicate it language agnostic wise)
    * Look into pandas, excel, powerbi, tableau
    * D3js, Chartjs, Plotlyjs, Highcharts
2) Present data on a UI interface
    * Input data into a basic frontend UI dashboard with charts and visuals that you create yourself using
3) Get the condensed data

Extra: Search for Wikipedia's API to extract data directly rather than manually HTTP calling their webpage and parsing through the 
data manually. This is just to show that I can webscrape and get what I need in a situation where I don't have an accessible API, at the
moment.

Note: Always provide a user agent header property when making a HTTP request when scraping. Some sites automatically block you if
you don't provide one and it's just easier to avoid the issue.

1) Scrape the top grossing movies of all time (You could arguably grab this list by hand,
but the idea of this project is to web scrape. )
2) Filter by studio, director, genre, year released, budget, cast

* Better approach may to pick a couple of the top film studios in the US. Display studio or current top films.
When pulling the film list -> list studio -> bring up list of films under studio -> list top films
of that studio etc, what genres sell the best, what actors are consistently in the best selling movies
* Be able to filter films by the amount grossed (1 mil, 10 mil, 100 mil, 1 billion)

*You can also extract the top rated films of imdb, although it blocks access to a lot of information behind a paywall
"""

import requests
from bs4 import BeautifulSoup

# Make HTTP GET request to top grossing films worldwild of all time
url = "https://en.wikipedia.org/wiki/List_of_highest-grossing_films"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:147.0) Gecko/20100101 Firefox/147.0'
}

r = requests.get(url, headers=headers)

# Use BeautifulSoup to extract all of the first table (high grossing films list) from the Wiki page
soup = BeautifulSoup(r.text, 'html.parser')

#Both of these statements get the first table element in the html page
#soup.find_all('table')[0]
#soup.table

""" For some reason when I manually inspect the page, there is a thead element which encapsulates the 
heading fields of the rows (i.e. rank, peak, title, worldwide gross, year, ref), but when I make the 
HTTP request using requests, it all comes back under tbody, with no thead at all. It doesn't prevent
me from being able to extract the data (I just have to ignore the first tr element), but I don't know
why this happens/occurs"""
#[:6], [6:]
#print(soup.table.find_all("th")[6:])
#print(soup.table.find_all("tr")[1])

#Pull each movie tr with its data from the high-grossing films table
#print(soup.table.find_all("tr")[1:])

"""
Extract the data from each row. The data is structured as follows:

*td (rank) | td (peak) | *th (title) | *td (gross) | *td (year) | td (ref)

th Title element - inspect this for the anchor element inside which contains a link to the movie's
dedicated Wikipedia page where you can extract additional data on that film.
"""

top_films = soup.table.find_all("tr")[1:]
formatted_top_films = []

wiki_url_root = "https://en.wikipedia.org"

for film in top_films:

    raw_rank, raw_peak, raw_gross, raw_year, raw_ref = film.find_all("td")

    if(raw_gross.sup):
        raw_gross.sup.decompose()
    
    formatted_top_films.append({
        "title": film.th.a.string,
        "rank": int(raw_rank.string),
        "year": int(raw_year.string),
        "gross": raw_gross.string
    })

with open("top_films.txt", "w", encoding="utf-8") as f:
    for film in formatted_top_films:
        f.write("title: " + film["title"] + ", rank: " + str(film["rank"]) + ", year: " + str(film["year"])
                + ", gross: " + film["gross"])
