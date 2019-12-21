from datetime import datetime, date
from pykeyboard import PyKeyboard



k = PyKeyboard()
# k.press_keys(['command','shift','3'])
now = datetime.now()
current_time = now.strftime("%I.%M.%S %p")
if current_time[0]=='0':
    current_time=current_time[1:]
print(current_time)

today= date.today()
current_date = today.strftime("%Y-%m-%d")
print(current_date)
