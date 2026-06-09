import requests
from io import BytesIO
from PIL import Image

endpoint = "https://epic.gsfc.nasa.gov/api/natural"
# Replace DEMO_KEY below with your own key if you generated one.
api_key = "c3MeMlGDUIrbSxzLc7YyXVgn9d8go3Cc9sdnyzSH"
#query_params = {"api_key": api_key, "earth_date": "2020-07-01"}
response = requests.get(endpoint)
print(response.status_code)
data = response.json()

if data:
    # Get the first image dictionary from the list
    first_item = data[0]
    
    image_name = first_item['image']  # e.g., 'epic_1b_2026060604555'
    date_string = first_item['date']  # e.g., '2026-06-06 00:41:06'
    
    # 2. NASA requires the date formatted as YYYY/MM/DD to locate the file path
    # Extracting just the year, month, and day parts:
    date_part = date_string.split(" ")[0]  # '2026-06-06'
    year, month, day = date_part.split("-")
    
    # 3. Construct the official archive URL for the PNG image
    # Note: We append the api_key to the image URL as well
    image_url = f"https://epic.gsfc.nasa.gov/archive/natural/{year}/{month}/{day}/png/{image_name}.png?api_key={api_key}"
    print(f"Fetching image from: {image_url}")
    
    # 4. Download the image data
    img_response = requests.get(image_url)
    
    if img_response.status_code == 200:
        # Convert the raw download bytes into an actual viewable image object
        img = Image.open(BytesIO(img_response.content))
        
        # Show the image using your computer's default photo viewer
        img.show()
        
        # Optional: Save it locally in your PCvision folder if you want to keep it
        img.save(f"{image_name}.png")
    else:
        print(f"Failed to download image. Status: {img_response.status_code}")
else:
    print("No image data returned from the API.")