
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_user(user_id):
    try:
        response = requests.get(
            f"{BASE_URL}/users/{user_id}",
            timeout=10
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        print(f"API Error: {error}")
        return None


def get_user_posts(user_id):
    try:
        response = requests.get(
            f"{BASE_URL}/posts",
            params={"userId": user_id},
            timeout=10
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        print(f"API Error: {error}")
        return []
