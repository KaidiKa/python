"""API exercise."""
from typing import Any
import requests
import requests.exceptions
from requests import RequestException, Response


def get_request(url: str) -> int:
    """
    Send an HTTP GET request to the specified URL.

    Return the resulting response object status code.

    :param url: The URL to which the GET request will be sent.
    :return: Server's response to the request.
    """
    response = requests.get(url)
    return response.status_code


def get_request_error_handling(url: str) -> int | requests.RequestException:
    """
    Send an HTTP GET request to the specified URL with error handling.

    Handle any exceptions that may occur during the request.

    :param url: The URL to which the GET request will be sent.
    :return: Server's response object or the exception object if an error occurs.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.status_code

    except requests.RequestException as error:
        print(f"Error during GET request: {error}")
        return error


def post_request(url: str, data: dict) -> Response | RequestException:
    """
    Send an HTTP POST request with JSON data to the specified URL.

    Handle any exceptions that may occur during the request.

    :param url: The URL to which the POST request will be sent.
    :param data: Dictionary to be sent along with the POST request.
    :return: Server's response json object or the exception object if an error occurs.
    """
    try:
        response = requests.post(url, json=data)
        response.raise_for_status()
        return response

    except requests.RequestException as error:
        return error


def delete_request(url: str) -> int | requests.RequestException:
    """
    Send an HTTP DELETE request to the specified URL.

    Handle any exceptions that may occur during the request.

    :param url: The URL to which the DELETE request will be sent.
    :return: Server's response status code or the exception object if an error occurs.
    """
    try:
        response = requests.delete(url)
        response.raise_for_status()
        return response.status_code

    except requests.RequestException as error:
        return error


def stream_request(url: str) -> str:
    """
    Send an HTTP GET request to the specified URL and stream the response.

    More information:
    https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests

    Return a string containing the streamed content.

    :param url: The URL to send the GET request to.
    :return: A string containing the streamed content.
    """
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        streamed_content = ""
        for line in response.iter_lines():
            if line:
                streamed_content += line.decode("utf-8")
        return streamed_content

    except requests.RequestException as error:
        return f"Error: {error}"


def get_authenticated_request(url: str, auth_token: str) -> Any | requests.RequestException:
    """
    Send an authenticated HTTP GET request using the provided token.

    Note: Do not push your auth token into GIT.

    :param url: The URL to which the GET request will be sent.
    :param auth_token: The authentication token for the request.
    :return: Server's response json object or the exception object if an error occurs.
    """
    headers = {
        'Authorization': f'Bearer {auth_token}'
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        return error


def advanced_user_filter(url, min_followers: int, min_posts: int, min_following: int) -> list:
    """
    Fetch user data from a URL and filter based on specified criteria.

    Return specific fields for users meeting the follower, post, and following thresholds.
    Each user in the returned list has to include their username, full_name, followers, following, and posts.

    :param url: URL for user data.
    :param min_followers: Minimum followers required.
    :param min_posts: Minimum posts required.
    :param min_following: Minimum following required.
    :return: List of user data dictionaries.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()
        user_data = response.json()

        filtered_users = [
            {
                'username': user['username'],
                'full_name': user['full_name'],
                'followers': user['followers'],
                'following': user['following'],
                'posts': user['posts'],
            }
            for user in user_data
            if user['followers'] >= min_followers and user['posts'] >= min_posts and user['following'] >= min_following
        ]

        return filtered_users

    except requests.RequestException as error:
        print(f"Error fetching data: {error}")
        return []


def fetch_aggregate_data(url: str) -> dict:
    """
    Process a list of JSON objects to aggregate specific data points.

    Aggregate such as the total and average number of followers,
    posts, and following for all users.

    https://cs.taltech.ee/services/ex14/json-data

    The dictionary should have the following information:
    - 'average_followers'
    - 'average_following'
    - 'average_posts'
    - 'total_followers'
    - 'total_following'
    - 'total_posts'

    :param url: URL from which to fetch user data.
    :return: Aggregated data including total and average values.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()
        user_data = response.json()
        total_followers = 0
        total_following = 0
        total_posts = 0

        for user in user_data:
            total_followers += user.get('followers', 0)
            total_following += user.get('following', 0)
            total_posts += user.get('posts', 0)

        total_users = len(user_data)
        average_followers = total_followers / total_users if total_users > 0 else 0
        average_following = total_following / total_users if total_users > 0 else 0
        average_posts = total_posts / total_users if total_users > 0 else 0

        aggregated_data = {
            'average_followers': average_followers,
            'average_following': average_following,
            'average_posts': average_posts,
            'total_followers': total_followers,
            'total_following': total_following,
            'total_posts': total_posts,
        }
        return aggregated_data

    except requests.RequestException as error:
        print(f"Error fetching data: {error}")
        return {}


if __name__ == '__main__':
    print(get_request("https://www.google.com"))  # 200
    print(stream_request("https://restful-api.dev/"))
    print(advanced_user_filter(
        "https://cs.taltech.ee/services/ex14/json-data",
        750000, 900, 2500))
    print(fetch_aggregate_data(
        "https://cs.taltech.ee/services/ex14/json-data"))
