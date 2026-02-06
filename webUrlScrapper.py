import requests
from bs4 import BeautifulSoup
import re
from bale_token import user_id
from bale import sendMessage

# لینک تلگرام
url = 'https://t.me/s/digimoviez_site'

# ارسال درخواست به صفحه
response = requests.get(url)

# اگر درخواست موفق بود
if response.status_code == 200:
    # ایجاد شیء BeautifulSoup برای تجزیه HTML
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # پیدا کردن تمام پیام‌ها با تگ <div class="tgme_widget_message_bubble">
    messages = soup.find_all('div', class_='tgme_widget_message_bubble')
    
    # پیمایش بر روی پیام‌ها
    for message in messages:
        # بررسی متن پیام برای یافتن لینک خاص
        if 'بدون فیلتر دیجی موویز' in message.text:
            # جستجوی لینک‌های وب با ریجکس
            links = re.findall(r'https?://[^\s]+/', message.text)
            if links:
                # for link in links:
                #     print(f"link: {link.strip()}")
                link = links[0].strip()
                # print(f"link: {link}")
                print(link)
                sendMessage(user_id, f"لینک جدید: {link}")
            else:
                print(f"message: {message.text.strip()}")
            
else:
    print(f"fetching page failed with status code: {response.status_code}")
