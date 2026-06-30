import requests
from concurrent.futures import ThreadPoolExecutor
import time

URL = "http://localhost:5000/"
CONCURRENT_USERS = 1000
REQUESTS_PER_USER = 10000


def hit_endpoint(user_id):
    session = requests.Session()

    for i in range(REQUESTS_PER_USER):
        try:
            response = session.get(URL, timeout=5)
            print(
                f"[User {user_id}] Request {i + 1}: "
                f"{response.status_code}"
            )
        except Exception as e:
            print(f"[User {user_id}] Error: {e}")


def main():
    start = time.time()

    with ThreadPoolExecutor(max_workers=CONCURRENT_USERS) as executor:
        for user in range(CONCURRENT_USERS):
            executor.submit(hit_endpoint, user)

    print(f"\nCompleted in {time.time() - start:.2f} seconds")


if __name__ == "__main__":
    main()