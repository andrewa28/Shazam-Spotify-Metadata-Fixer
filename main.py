from pykeyboard import PyKeyboard
from datetime import datetime, date
import time
from pydub import AudioSegment
from pydub.playback import play
from PIL import Image
import pytesseract


sound = AudioSegment.from_mp3('/Users/andrew/Desktop/01 لما بنتولد.mp3')
eight_seconds = 8 * 1000
first_8_seconds = sound[:eight_seconds]
k = PyKeyboard()
k.press_keys(['alternate','command','s'])
play(first_8_seconds)
k.press_keys(['command','shift','3'])

now = datetime.now()
current_time = now.strftime("%I.%M.%S %p")
if current_time[0]=='0':
    current_time=current_time[1:]

today= date.today()
current_date = today.strftime("%Y-%m-%d")
time.sleep(2)
image = Image.open('/Users/andrew/Desktop/Screen Shot '+current_date+' at '+current_time+'.png')


box = (2400, 50, 2800, 400)
cropped_image = image.crop(box)
print(pytesseract.image_to_string(cropped_image,lang='eng+ara'))




