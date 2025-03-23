from artwork import get_artworks
def main():
    artwork = input("Artwork: ")
    artworks = get_artworks(query=artwork, limit=3)
    print(f"*{artwork}")

main()
