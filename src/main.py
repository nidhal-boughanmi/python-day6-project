
from api import get_user, get_user_posts


def main():
    print("=== AI Engineering - API Explorer ===")

    user_id = input("Enter user ID (1-10): ")

    if not user_id.isdigit() or not 1 <= int(user_id) <= 10:
        print("Invalid user ID.")
        return

    user_id = int(user_id)

    user = get_user(user_id)

    if user:
        print("\n--- User Information ---")
        print("Name:", user["name"])
        print("Email:", user["email"])
        print("Company:", user["company"]["name"])

        posts = get_user_posts(user_id)

        print("\n--- User Posts ---")
        for post in posts:
            print(f"\nTitle: {post['title']}")
            print(f"Body: {post['body']}")

        print(f"\nTotal posts: {len(posts)}")


if __name__ == "__main__":
    main()
