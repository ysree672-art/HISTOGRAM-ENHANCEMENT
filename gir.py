import cv2
import os

IMAGE_PATH = "example1.jpg"

print("Current folder:", os.getcwd())
print("Image exists:", os.path.exists(IMAGE_PATH))

img = cv2.imread(IMAGE_PATH, cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Image could not be loaded.")
else:
    print("Image loaded successfully!")