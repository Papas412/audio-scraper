import requests
from bs4 import BeautifulSoup
# import vlc (moved to play_audio for web-compatibility)

AUDIO_BOOKS = [
    {
        "name": "Pip and Posy - The Big Balloon",
        "url": "https://nosycrowaudio.com/pip-and-posy-the-big-balloon-board-book/",
    },
    {
        "name": "Pip and Posy - The Scary Monster",
        "url": "https://nosycrowaudio.com/pip-and-posy-the-scary-monster/",
    },
    {
        "name": "Pip and Posy - The Super Scooter",
        "url": "https://nosycrowaudio.com/pip-and-posy-the-super-scooter-board-book/",
    },
    {
        "name": "Pip and Posy - The Snowy Day",
        "url": "https://nosycrowaudio.com/pip-and-posy-the-snowy-day/",
    },
    {
        "name": "Pip and Posy - The Bedtime Frog",
        "url": "https://nosycrowaudio.com/pip-and-posy-the-bedtime-frog/",
    },
    {
        "name": "Pip and Posy - The Little Puddle",
        "url": "https://nosycrowaudio.com/pip-and-posy-the-little-puddle-board-book/",
    },
    {
        "name": "Pip and Posy - The New Friend",
        "url": "https://nosycrowaudio.com/pip-and-posy-the-new-friend/",
    },
    {
        "name": "Pip and Posy - The Christmas Tree",
        "url": "https://nosycrowaudio.com/pip-and-posy-the-christmas-tree/",
    },
    {
        "name": "Pip and Posy - The Friendly Snail",
        "url": "https://nosycrowaudio.com/pip-and-posy-the-friendly-snail/",
    },
    {
        "name": "Pip and Posy - The Birthday Party",
        "url": "https://nosycrowaudio.com/pip-and-posy-the-birthday-party/",
    },
    ]

def audio_source_finder(url):
    response = requests.get(url, timeout=30)
    if response.status_code != 200:
        print(f"Error: {response.status_code}")
        return None
    soup = BeautifulSoup(response.text, 'html.parser')
    audio_tag = soup.find('audio')
    if audio_tag and audio_tag.get('src'):
        return audio_tag.get('src')
    else:
        source_tag = soup.find('source')
        if source_tag and source_tag.get('src'):
            return source_tag.get('src')
        else:
            return None

def play_audio(url):
    import vlc
    print(f"Playing audio from {url}")
    audio_url = audio_source_finder(url)
    if audio_url is None:
        print("No audio URL found")
        return
    vlc_player = vlc.MediaPlayer(audio_url)
    if vlc_player is None:
        print("Unable to create VLC player")
        return
    vlc_player.play()
    input("Press Enter to stop and return to the menu… ")
    vlc_player.stop()
    print("Audio stopped")



def print_menu():
    lines = [
        "    .---.       -- Nosycrow audiobooks --       .---.",
        "   /     \\     ~^~^~^~^~^~^~^~^~^~^~^~^~^~     /     \\",
        "  '-------'       Pip & Posy — pick a story   '-------'",
    ]
    for line in lines:
        print(line)
    print()
    title = " Available tales "
    rows = [f" {i}. {book['name']}" for i, book in enumerate(AUDIO_BOOKS, start=1)]
    inner_w = max(len(title), max(len(r) for r in rows))
    bar = "+" + "-" * (inner_w + 2) + "+"
    print(bar)
    print(f"| {title.center(inner_w)} |")
    print(bar)
    for row in rows:
        print(f"| {row.ljust(inner_w)} |")
    print(bar)
    print()

def main():
    while True:
        print_menu()
        choice = input("Enter the number of the audio you want to play or 'q' to quit: ")
        if choice.isdigit():
            choice = int(choice)
            if choice > 0 and choice <= len(AUDIO_BOOKS):
                play_audio(AUDIO_BOOKS[choice-1]['url'])
            else:
                print("Invalid choice")
        elif choice == 'q':
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
