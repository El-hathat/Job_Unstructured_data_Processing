import pytesseract
from PIL import Image

# Load the image
img = Image.open("/home/elhathat/Documents/hatdata/AutoFormation/Data Engineering projects/Unstructured_data_streaming/input/image-input/img.png")

# Extract text
text = pytesseract.image_to_string(img)

print(text)
