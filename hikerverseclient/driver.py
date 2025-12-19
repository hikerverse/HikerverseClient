import sys
from pprint import pprint

# Example usage of HikerverseAPIClient

from client import HikerverseAPIClient

# Initialize the client with the base URL of the API server
base_url = "http://127.0.0.1:8000"
client = HikerverseAPIClient(base_url)

commander_ident = None

# Example: Login with the registered user
try:
    login_response = client.login("25dfb71c-c1f8-4757-8f12-cbdec801115c@sss.com", "password")
    print("Login successful:", login_response)
    commander_ident = client.commander_ident
    print(f"Commander ident found: {commander_ident}")
except Exception as e:
    print("Error during login:", e)



# Example: Get commands (requires authentication)
try:
    commands = client.get_commands()
    print("Commands:", commands)
except Exception as e:
    print("Error fetching commands:", e)


sc_ident = None
# Example: Get commands (requires authentication)
try:
    spacecraft = client.get_spacecraft()
    print("Found spacecraft:")
    for sc in spacecraft:
        print(f"    {sc['name']} ID: {sc['id']}")

    sc_ident = spacecraft[0]['id']
except Exception as e:
    print("Error fetching spacecraft:", e)


try:
    spacecraft = client.connect_spacecraft(sc_ident=sc_ident)
    print("Connected spacecraft:", spacecraft)
except Exception as e:
    print("Error fetching spacecraft:", e)




command_list = [
    # {"device_id": "main_computer", "command": "boot", "args": {}},
    # {"device_id": "main_computer", "command": "list_commandable_devices", "args": {}},
    # {"device_id": "battery", "command": "activate", "args": {}},
    # {"device_id": "subspace_harvester", "command": "activate", "args": {}},
    # {"device_id": "thruster", "command": "activate", "args": {}},
    # {"device_id": "subspace_harvester", "command": "get_current_power_output", "args": {}},
    # {"device_id": "thruster", "command": "set_thrust", "args": {"thrust": 100.0}},
    {"device_id": "thruster", "command": "get_thrust", "args": {}}
]


try:
    for _cmd in command_list:
        result_ = client.command(sc_ident=sc_ident, command=_cmd)
        print(result_)
except Exception as e:
    print("Error command spacecraft:", e)


sys.exit()
# Example: Logout the user
try:
    pass
    logout_response = client.logout()
    print("Logout successful:", logout_response)
except Exception as e:
    print("Error during logout:", e)
