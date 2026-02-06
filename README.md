# digimoviez url scrapper

get latest link of digimoviez no filter URL and send to bale with bale bot token.

#### install requirements with (my python 3.14):

`pip install -r requirements.txt`



## Project Overview

This project is a web scraper designed to extract specific URLs from messages in a public Telegram channel. It uses Python, along with libraries such as `requests`, `BeautifulSoup`, and `re` (regular expressions), to fetch and parse the HTML content of the channel's web page. The scraper searches for messages containing a specific phrase, and if it finds it, extracts a URL embedded in the message. Once the URL is found, the scraper sends a notification with the extracted link using the `bale` API.

### Key Features:

1. **Telegram Web Scraping** : The script scrapes the Telegram channel located at `https://t.me/s/digimoviez_site`.
2. **HTML Parsing** : It parses the channel’s page to locate messages with the `<div class="tgme_widget_message_bubble">` tag.
3. **Content Filtering** : It searches for messages containing the phrase "بدون فیلتر دیجی موویز" (meaning "No Filter DigiMoviez") to identify relevant messages.
4. **URL Extraction** : Once the desired message is found, it uses regular expressions to extract any URL that matches the pattern for a DigiMoviez link (e.g., `https://digimoviez28.top/`).
5. **Notification System** : When a link is found, the script sends a notification with the link to a specified user via the `bale` messaging system.

### Requirements:

* **Python 3.x** : Make sure you have Python installed.
* **Libraries** :
* `requests`: For sending HTTP requests to fetch the page.
* `beautifulsoup4`: For parsing the HTML page and extracting relevant data.
* `re`: For using regular expressions to search for URLs within the messages.
* `bale`: A custom messaging API (used here for sending the extracted link).

You can install the necessary dependencies using the following command:

<pre class="overflow-visible! px-0!" data-start="1838" data-end="1881"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>pip install -r requirements.txt
</span></span></code></div></div></pre>

### Setup:


**Clone the repository** :












```
git clone https://github.com/alirezainallo/digimoviez-site-scrapper
```









**Install the dependencies** :

```
pip install -r requirements.txt
```



Set up `bale_token.py`** :

Ensure that your `user_id` is correctly set in the `bale_token.py` file. This user ID is needed to send notifications with the `bale` API.


### How it Works:

* The script first sends an HTTP request to the given Telegram URL and retrieves the page content.
* It then parses the HTML content using BeautifulSoup, searching for messages containing a specific tag (`tgme_widget_message_bubble`).
* Once the desired messages are found, it searches the message text for the specific phrase "بدون فیلتر دیجی موویز."
* If the phrase is found, the script uses a regular expression to extract the URL contained within the message.
* The script sends the extracted URL to a specified user via the `bale` API for notification.

### Example Output:

If the script finds a message with the correct phrase and a valid URL, it will output something like:

<pre class="overflow-visible! px-0!" data-start="2930" data-end="2963"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>https:</span><span>//digimoviez28.top/</span><span>
</span></span></code></div></div></pre>

And send a notification with this link.

### Notes:

* The `bale_token.py` file needs to be properly configured with your own `user_id` for notifications.
* Ensure that the Telegram channel is publicly accessible for this script to work correctly.
* This project can be easily customized to scrape different channels or search for different phrases and URLs.
