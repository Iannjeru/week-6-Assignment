import os
import requests
from urllib.parse import urlparse
from uuid import uuid4

url = input("Enter the image URL: ")

folder_name = "Fetched_Images"
os.makedirs(folder_name, exist_ok=True)

try:
    
    response = requests.get(url, timeout=10)
    response.raise_for_status()  


    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    
    if not filename or '.' not in filename:
        filename = f"image_{uuid4().hex}.jpg"


    file_path = os.path.join(folder_name, filename)


    with open(file_path, 'wb') as f:
        f.write(response.content)

    print(f" Image saved successfully as '{filename}' in '{folder_name}'.")

except requests.exceptions.RequestException as e:
    print(f" Failed to fetch image: {e}")