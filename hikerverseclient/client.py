import json
from functools import wraps
from typing import Dict

import requests

URL_LOGIN = "/login"
URL_LOGOUT = "/logout"

def handle_api_errors(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except requests.exceptions.HTTPError as http_err:
            print(f"HTTP error occurred: {http_err}")
        except requests.exceptions.ConnectionError as conn_err:
            print(f"Connection error occurred: {conn_err}")
        except requests.exceptions.Timeout as timeout_err:
            print(f"Timeout error occurred: {timeout_err}")
        except requests.exceptions.RequestException as req_err:
            print(f"An error occurred: {req_err}")
        return None  # Return None or handle the error appropriately
    return wrapper


class HikerverseAPIClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.token = None
        self.commander_ident = None
        self.session = requests.Session()

    @handle_api_errors
    def login(self, email, password):
        url = f"{self.base_url}{URL_LOGIN}"
        data = {"email": email, "password": password}
        response = self.session.post(url, json=data)
        response.raise_for_status()
        response_json = response.json()
        self.token = response_json.get("token")
        self.commander_ident = response_json.get("commander_ident")
        return response.json()

    @handle_api_errors
    def logout(self):
        url = f"{self.base_url}{URL_LOGOUT}"
        headers = {"Authorization": f"Bearer {self.token}"}
        response = self.session.post(url, headers=headers)
        response.raise_for_status()
        return response.json()

    @handle_api_errors
    def get_commands(self):
        url = f"{self.base_url}/commands"
        headers = {"Authorization": f"Bearer {self.token}"}
        response = self.session.get(url, headers=headers)
        response.raise_for_status()
        return response.json()

    @handle_api_errors
    def get_spacecraft(self):
        url = f"{self.base_url}/spacecraft"
        headers = {"Authorization": f"Bearer {self.token}"}
        response = self.session.get(url, headers=headers)
        response.raise_for_status()
        return response.json()

    @handle_api_errors
    def create_command(self, command_data):
        url = f"{self.base_url}/commands"
        headers = {"Authorization": f"Bearer {self.token}"}
        response = self.session.post(url, headers=headers, json=command_data)
        response.raise_for_status()
        return response.json()

    @handle_api_errors
    def connect_spacecraft(self, sc_ident):
        url = f"{self.base_url}/spacecraft_connect"
        headers = {"Authorization": f"Bearer {self.token}"}
        data = {"sc_ident": sc_ident}
        response = self.session.post(url, headers=headers, json=data)
        response.raise_for_status()
        return response.json()

    @handle_api_errors
    def command(self, sc_ident, command: Dict[str, str]):
        url = f"{self.base_url}/instant_command"
        headers = {"Authorization": f"Bearer {self.token}"}
        data = {"spacecraft_ident": sc_ident, "command": command}
        response = self.session.post(url, headers=headers, json=data)
        response.raise_for_status()
        return response.json()
