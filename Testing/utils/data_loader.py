import json
import os

def load_test_data(file_name="login_data.json"):
    base_path = os.path.dirname(__file__)
    data_path = os.path.join(base_path, "..", "test_data", file_name)
    with open(data_path, "r") as file:
        return json.load(file)

def get_valid_credentials():
    data = load_test_data('login_data.json')
    return data['valid_credentials']

def load_credentials():
    with open('test_data/login_data.json', 'r') as f:
        return json.load(f)