import requests
import random

def generate_username():
    response = requests.get("https://random-data-api.com/api/name/random_name?gender=male")
    
    if response.status_code == 200:
        data = response.json()
        male_name = data["first_name"]
        numbers = ''.join(random.choices('0123456789', k=15))
        return f"{male_name.lower().replace(' ', '')}{numbers}"
    
    return None

if __name__ == '__main__':
    while True:
        username = generate_username()
        if username:
            print(f"Hi {username}")
        else:
            print("Failed to generate username. Please try again later.")