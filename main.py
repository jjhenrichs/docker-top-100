import random
import requests
from bs4 import BeautifulSoup

# web scrape from Billboard Top 100 and print out the songs and the associatte artist

URL = 'https://www.billboard.com/charts/hot-100/'

response = requests.get(URL)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    # Find the song and artist elements
    songs = soup.select("li ul li h3")  # Adjust selector based on the site's structure
    artists = soup.select("div ul li ul li span.a-no-trucate")  # Adjust selector based on the site's structure

    # Loop through the songs and artists
    print(f"{'Rank':<5}{'Song':<50}{'Artist'}")
    for idx, (song, artist) in enumerate(zip(songs, artists), start=1):
        print(f"{idx:<5}{song.get_text(strip=True):<50}{artist.get_text(strip=True)}")


else:
    print(f"Failed to fetch the webpage: {response.status_code}")

