import requests

def main():
    print("search the art institute of chicago!")
    artist = input("Artist: ")
    try:
        response = requests.get(
            "https://api.artic.edu/api/v1/artworks/search",
            {"q": artist}
            )
        response.raise_for_status()
    except requests.HTTPError:
        print("couldn't complete requests!")
        return
    content = response.json()
    for artwork in content["data"]:
        print(f"* {artwork['title']}")

main()
