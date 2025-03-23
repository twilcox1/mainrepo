import requests
def main():
    artwork = input("Artwork: ")
    artworks = get_artworks(query=artwork, limit=3)
    print(f"*{artwork}")

    def get_artworks(query, limit):
        try:
            response = requests.get(
                "https://api.artic.edu/api/v1/artworks/search", {"q": query, "}
            )
