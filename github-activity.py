import sys
import urllib.request
import urllib.error
import json

def fetch_activity(username):
    url = f"https://api.github.com/users/{username}/events"

    try:
        response = urllib.request.urlopen(url)
        data = response.read()
        return json.loads(data)

    except urllib.error.HTTPError as e:
        if e.code == 404:
            print("User not found!")
        else:
            print("HTTP Error:", e.code)
        return None

def display_activity(events):
    for event in events[:10]:
        event_type = event['type']
        repo = event['repo']['name']

        if event_type == "PushEvent":
            commits = len(event['payload'].get('commits', []))
            print(f"- Pushed {commits} commits to {repo}")

        elif event_type == "IssuesEvent":
            print(f"- Opened an issue in {repo}")

        elif event_type == "WatchEvent":
            print(f"- Starred {repo}")

        else:
            print(f"- {event_type} in {repo}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <username>")
        return

    username = sys.argv[1]
    events = fetch_activity(username)

    if events:
        display_activity(events)

if __name__ == "__main__":
    main()