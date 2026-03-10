import json
from pathlib import Path

import httpx


def fetch_posts(url: str) -> list[dict]:

    try:

        with httpx.Client(timeout=10.0) as client:

            response = client.get(url)

            response.raise_for_status()

            return response.json()

    except httpx.RequestError as e:
        print("Error de conexión:", e)
        return []

    except httpx.HTTPStatusError as e:
        print("Error HTTP:", e)
        return []


def save_posts(posts: list[dict], output_path: Path) -> None:

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(posts, file, indent=2)


def download_stream(url: str, output_path: Path) -> None:

    with httpx.stream("GET", url) as response:

        with open(output_path, "wb") as file:

            for chunk in response.iter_bytes():
                file.write(chunk)


def main() -> None:

    url = "https://jsonplaceholder.typicode.com/posts"

    output_path = Path("data/posts.json")

    posts = fetch_posts(url)

    if posts:

        save_posts(posts, output_path)

        print("Posts guardados en JSON")


if __name__ == "__main__":
    main()
