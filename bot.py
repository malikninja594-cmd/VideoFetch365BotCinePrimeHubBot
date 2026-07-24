import telebot
import os
from flask import Flask
from threading import Thread

# Replit ko 24/7 online rakhne ke liye Flask server
app = Flask(__name__)

@app.route('/')
def home():
    return "Manual Movie Bot is running!"

def run_server():
    app.run(host="0.0.0.0", port=8080)

# Environment Variable se Bot Token uthana
BOT_TOKEN = os.environ.get('8374002884:AAFjdvMV4ni31ks9IAKmJWkvaR3fE0n3Anc')
bot = telebot.TeleBot("8374002884:AAFjdvMV4ni31ks9IAKmJWkvaR3fE0n3Anc")

# ==========================================
# 📌 YAHAN AAP APNA MANUAL DATA DAALENGE
# ==========================================
# Rules: 
# 1. Movie ka main naam hamesha chhote aksharon (lowercase) mein likhein.
# 2. Poster ke liye aap direct Google/IMDb ki image link daal sakte hain.
MOVIE_DATA = {
    "kalki 2898 ad": {
        "poster": "https://m.media-amazon.com/images/M/MV5BMjA5OTExMzgtOTI5Zi00Mjk1LTgzNmUtNmFiNTA0OWRiMDU1XkEyXkFqcGdeQXVyMTE0MzY0NjE1._V1_.jpg", 
        "link": "https://1024terabox.com/s/1qltCvqJLP-NiwACOdUiK4Q",
        "caption": "🎬 **Kalki 2898 AD (2026)**\n\nPrabhas aur Amitabh Bachchan ki epic sci-fi action movie."
    },
    "12th fail": {
        "poster": "https://m.media-amazon.com/images/M/MV5BNDQwNDhlN2UtYjIyZi00N2EzLThmYjUtNTRmNzkzZGE0YWFmXkEyXkFqcGdeQXVyMTUzNTgzNzM0._V1_FMjpg_UX1000_.jpg",
        "link": "https://1024terabox.com/s/1qltCvqJLP-NiwACOdUiK4Q",
        "caption": "🎬 **12th Fail (2023)**\n\nRestart! Manoj Kumar Sharma ki bahut hi inspirational UPSC journey."
    },
    "animal": {
        "poster": "https://m.media-amazon.com/images/M/MV5BNGViM2M4NmUtYWQwMi00NTE4LTkwNDMtMTNlNWY3ZTU1YWNlXkEyXkFqcGdeQXVyMTI1NDEyNTM5._V1_.jpg",
        "link": "https://1024terabox.com/s/1Lcs5QglxZmPT5-5Lkmgefg",
        "caption": "🎬 **Animal (2023)**\n\nRanbir Kapoor ka khatarnak action aur intense drama."
    },
    "jawan": {
        "poster": "https://m.media-amazon.com/images/M/MV5BOWI5YTUxOWEtZmRiZS00ZmQxLWE2NzctYTRiODA2NzE1ZjczXkEyXkFqcGdeQXVyMDM2NDM2MQ@@._V1_FMjpg_UX1000_.jpg",
        "link": "https://1024terabox.com/s/1sPwqnB8nCfS93_Z5lJLW6Q",
        "caption": "🎬 **Jawan (2023)**\n\nShah Rukh Khan ka mass action aur ek powerful social message."
    },
    "kgf chapter 2": {
        "poster": "https://m.media-amazon.com/images/M/MV5BMzMwMTAwODItMDZjMC00ZWJjLThiYmItYTNmYjBhYTUyYWNlXkEyXkFqcGdeQXVyMTA3MDk2NDg2._V1_FMjpg_UX1000_.jpg",
        "link": "https://terasharefile.com/s/1p5T6w0rWZKhOwDb1LCPm2A",
        "caption": "🎬 **KGF: Chapter 2 (2022)**\n\nRocky Bhai ki kahani ka sabse dhamakedar hissa. Action packed!"
    },
    "rrr": {
        "poster": "https://m.media-amazon.com/images/M/MV5BODUwNDNjYzctODUxNDAwNTI0MTA3NC00Mjk0MTY@._V1_FMjpg_UX1000_.jpg",
        "link": "https://terasharefile.com/s/1E697gDEM9xlG2drF1yR0hg",
        "caption": "🎬 **RRR (2022)**\n\nRam Charan aur Jr NTR ki dosti aur British rule ke khilaf bagawat."
    },
    "dangal": {
        "poster": "https://m.media-amazon.com/images/M/MV5BMTQ4MzQzMzM2Nl5BMl5BanBnXkFtZTgwMTQ1NzU3MDI@._V1_FMjpg_UX1000_.jpg",
        "link": "https://1024terabox.com/s/1QB82aUe0Xhn_jd7_v1GcWw",
        "caption": "🎬 **Dangal (2016)**\n\nMahavir Singh Phogat aur unki betiyon ki gold medal jeetne ki sachhi kahani."
    },
    "3 idiots": {
        "poster": "https://m.media-amazon.com/images/M/MV5BNTkyOGVjMGEtNmQzZi00NzFlLTlhOWQtODYyMDc2ZGJmYzFhXkEyXkFqcGdeQXVyNjU0OTQ0OTY@._V1_FMjpg_UX1000_.jpg",
        "link": "https://teraboxlink.com/s/1DRVYf0mBo6T1wlzjL1Yrbw",
        "caption": "🎬 **3 Idiots (2009)**\n\nAll is well! Dosti aur education system par ek behtareen comedy-drama."
    },
    "pk": {
        "poster": "https://m.media-amazon.com/images/M/MV5BMTYzOTE2NjkxN15BMl5BanBnXkFtZTgwMDgzMTg0MzE@._V1_FMjpg_UX1000_.jpg",
        "link": "https://1024terabox.com/s/1QmH5lTgB5RWCOSgF0NYypg",
        "caption": "🎬 **PK (2014)**\n\nEk alien jo earth par aakar bhagwan aur dharam ke baare mein sawal poochta hai."
    },
    "super 30": {
        "poster": "https://m.media-amazon.com/images/M/MV5BMjQwNzIwODgwNV5BMl5BanBnXkFtZTgwMDcwNjI2NzM@._V1_FMjpg_UX1000_.jpg",
        "link": "https://terafileshare.com/s/1sX6V0jHwxg0yFExhLRedzg",
        "caption": "🎬 **Super 30 (2019)**\n\nAnand Kumar ki kahani jo gareeb bachhon ko IIT ke liye taiyar karte hain."
    }
}
# ==========================================

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        "🍿 **Hello! Main Terabox Movie Bot hoon.**\n\n"
        "Mujhe kisi bhi movie ka naam bhejein, aur agar woh mere database mein hogi, "
        "toh main aapko uska Terabox download link de dunga."
    )
    bot.reply_to(message, welcome_text, parse_mode="Markdown")

@bot.message_handler(func=lambda message: True)
def handle_movie_request(message):
    # User jo bhi likhega, usko pehle chhote aksharon (lowercase) mein badal denge 
    # taaki match karne mein aasani ho (e.g. "KALKI" aur "kalki" dono match ho jayenge)
    user_movie = message.text.strip().lower()
    
    # Check karna ki user ki movie humare MOVIE_DATA mein hai ya nahi
    if user_movie in MOVIE_DATA:
        movie_info = MOVIE_DATA[user_movie]
        
        poster_url = movie_info["poster"]
        terabox_link = movie_info["link"]
        caption_text = f"{movie_info['caption']}\n\n🔗 **Download Link:** {terabox_link}"
        
        try:
            # Movie ka poster aur Terabox link ek sath bhejna
            bot.send_photo(message.chat.id, poster_url, caption=caption_text, parse_mode="Markdown")
        except Exception as e:
            # Agar kabhi internet issue ki wajah se poster load na ho, toh sirf text message bhej dena
            bot.reply_to(message, caption_text, parse_mode="Markdown")
    else:
        # Agar movie list mein nahi hai
        bot.reply_to(message, "❌ Sorry, yeh movie abhi upload nahi ki gayi hai ya fir aapne naam ki spelling galat likhi hai.")

if __name__ == "__main__":
    # Server start karna
    server_thread = Thread(target=run_server)
    server_thread.start()
    
    # Bot start karna
    print("Manual Movie Bot is starting...")
    bot.infinity_polling()
