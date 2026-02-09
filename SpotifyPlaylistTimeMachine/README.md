# 🎵 Billboard Hot 100 Time Machine

A Python project that lets you travel back in time and fetch the Billboard Hot 100 songs from any historical date.

Simply enter a date and the program scrapes Billboard.com to retrieve the top 100 tracks from that day.

Perfect beginner-to-intermediate web scraping project using:

- Python
- Requests
- BeautifulSoup

---

## 🚀 Features

- User input for historical date (YYYY-MM-DD)
- Sends HTTP requests with headers (avoids bot blocking)
- Scrapes Billboard Hot 100 song titles
- Outputs all 100 songs in order
- Basic error handling

---

## 📦 Project Structure

billboard-hot-100-time-machine/
│
├── main.py
├── requirements.txt
└── README.md


---

## ⚙️ Installation

### 1. Clone repository

```bash
git clone https://github.com/yourusername/billboard-hot-100-time-machine.git
cd billboard-hot-100-time-machine
2. Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
3. Install dependencies
pip install -r requirements.txt
▶️ Usage
Run the program:

python main.py
Enter a date when prompted:

Which year would you like to travel to? Type the date in YYYY-MM-DD format:
2000-08-12
Output:

1. Incomplete
2. Bent
3. It's Gonna Be Me
...
🧠 How It Works
Takes a date from the user.

Builds a Billboard Hot 100 URL.

Sends HTTP request with User-Agent header.

Parses HTML using BeautifulSoup.

Extracts song titles from <h3> tags.

Displays the top 100 tracks.

🛠 Technologies Used
Python 3

Requests

BeautifulSoup4