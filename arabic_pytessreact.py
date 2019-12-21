from PIL import Image
import pytesseract

img = Image.open("/Users/andrew/Desktop/Screen Shot 2019-12-21 at 4.50.49 PM.png")
# img = Image.open("/Users/andrew/Desktop/french.png")

# img.load()
box = (2400, 50, 2800, 400)
cropped_image = img.crop(box)
text=pytesseract.image_to_string(cropped_image, lang='eng+ara')
# print(text)

f= open("guru99.txt","w+")
f.write(text)
f.close()

filepath = 'guru99.txt'
# with open(filepath) as fp:
#    line = fp.readline()
#    cnt = 1
#    while line:
#        print("Line {}: {}".format(cnt, line.strip()))
#        line = fp.readline()
#        cnt += 1

fp = open(filepath)
for i, line in enumerate(fp):
    if i == 0:
        print (line)
    elif i == 2:
        print(line)
fp.close()