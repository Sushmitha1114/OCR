import cv2
import requests
import io
import json
import os

# Path to the image you want to process
image_path = "image.png"

# Load the image
img = cv2.imread(image_path)
if img is None:
    print("Error: Image not found or failed to load.")
    exit()

print("Picture is detected.")

# Compress the image for API upload
_, compressed_image = cv2.imencode(".png", img, [1, 90])
file_bytes = io.BytesIO(compressed_image)

# OCR.space API endpoint and key
url_api = "https://api.ocr.space/parse/image"
api_key = "7f4a60ebb088957"  # Replace with your own key if needed

# Send image to OCR API
response = requests.post(
    url_api,
    files={image_path: file_bytes},
    data={"apikey": api_key, "language": "eng"}
)

# Decode and parse the result
result = response.content.decode()
result = json.loads(result)

parsed_results = result.get("ParsedResults")[0]
text_detected = parsed_results.get("ParsedText")

# Output detected text
print("Detected Text:")
print(text_detected)

# Save detected text to file
with open("text_detected.txt", "a+", encoding="utf-8") as f:
    f.write(text_detected + "\n")

print("Text written to file successfully.")

# Display the image
cv2.imshow("Detected Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Optionally delete the image after processing
# os.remove(image_path)


