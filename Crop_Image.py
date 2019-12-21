from PIL import Image
import pytesseract
image = Image.open('/Users/andrew/Desktop/Screen Shot 2019-12-21 at 4.14.07 PM.png')
print(image.size)
box = (2400, 50, 2800, 400)
cropped_image = image.crop(box)
cropped_image.save('cropped_image1.png')
print(pytesseract.image_to_string(cropped_image))