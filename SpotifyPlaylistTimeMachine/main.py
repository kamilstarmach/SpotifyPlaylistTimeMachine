import requests
from bs4 import BeautifulSoup


def get_billboard_songs(date):
    url = f"https://www.billboard.com/charts/hot-100/{date}"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
    }

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    song_tags = soup.select("li ul li h3")

    songs = [song.getText().strip() for song in song_tags]

    return songs


def main():
    date = input("Which year would you like to travel to? Type the date in YYYY-MM-DD format: ")

    try:
        songs = get_billboard_songs(date)

        print(f"\n🎵 Top 100 Songs from {date}:\n")

        for i, song in enumerate(songs, start=1):
            print(f"{i}. {song}")

        print(f"\n✅ Total songs scraped: {len(songs)}")

    except requests.exceptions.RequestException as e:
        print("❌ Error fetching Billboard data.")
        print(e)


if __name__ == "__main__":
    main()