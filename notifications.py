
import os
import requests

NTFY_TOPIC = os.getenv("NTFY_TOPIC")
NTFY_SERVER = "https://ntfy.sh"


def send_notification(job):
    if not NTFY_TOPIC:
        print("ERROR: NTFY_TOPIC is not configured.")
        return False

    title = job.get("title", "New job opportunity")
    company = job.get("company", "Unknown company")
    location = job.get("location", "Germany")
    url = job.get("url", "")

    message = (
        f"Company: {company}\n"
        f"Location: {location}\n"
        f"Categories: {', '.join(job.get('categories', []))}\n"
        f"Relevance score: {job.get('score', 0)}\n"
        f"Apply here: {url}"
    )

    try:
        response = requests.post(
            f"{NTFY_SERVER}/{NTFY_TOPIC}",
            data=message.encode("utf-8"),
            headers={
                "Title": title,
                "Priority": "high",
                "Tags": "briefcase"
            },
            timeout=20
        )

        response.raise_for_status()
        print(f"Notification sent: {title}")
        return True

    except requests.RequestException as error:
        print(f"Notification failed: {error}")
        return False


if __name__ == "__main__":
    print("NTFY notification module loaded.")
