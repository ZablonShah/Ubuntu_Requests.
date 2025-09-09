import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Prompt user for image URL
    url = input("🌍 Please enter the URL of an image: ").strip()
    
    # Create directory if it doesn't exist
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)
    
    try:
        # Request image from the internet
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error for HTTP issues

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If filename is missing, generate one
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Full path to save image
        filepath = os.path.join(folder, filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully fetched and saved as: {filepath}")

    except requests.exceptions.MissingSchema:
        print("⚠️ The URL you entered is not valid. Please include http:// or https://")
    except requests.exceptions.Timeout:
        print("⚠️ The request timed out. Please try again.")
    except requests.exceptions.HTTPError as http_err:
        print(f"⚠️ HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as e:
        print(f"⚠️ An error occurred while fetching the image: {e}")

if __name__ == "__main__":
    fetch_image()
