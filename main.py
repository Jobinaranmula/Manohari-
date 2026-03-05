import os
import yt_dlp
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# --- സെറ്റിംഗ്സ് ---
# നിങ്ങളുടെ ടോക്കൺ ഇവിടെ കൃത്യമായി നൽകുക
BOT_TOKEN = "8620685344:AAHwu-Hi8olxikyEZkcYKP4sA7GSzv9PgdY"

async def download_and_send(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    chat_id = update.message.chat_id

    if not url.startswith(("http://", "https://")):
        await update.message.reply_text("ദയവായി ഒരു വീഡിയോ ലിങ്ക് അയക്കുക.")
        return

    status_msg = await update.message.reply_text("വീഡിയോ പ്രോസസ്സ് ചെയ്യുന്നു... ⏳")

    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': f'downloads/%(title)s.%(ext)s',
        'quiet': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        await status_msg.edit_text("അപ്‌ലോഡ് ചെയ്യുന്നു... 📤")
        with open(filename, 'rb') as video:
            await update.message.reply_video(video=video, caption=f"Downloaded: {info.get('title')}")
        
        os.remove(filename)
        await status_msg.delete()

    except Exception as e:
        await status_msg.edit_text(f"പിശക്: {str(e)}")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_and_send))
    print("ബോട്ട് ഓൺ ആയി...")
    app.run_polling()

if __name__ == '__main__':
    if not os.path.exists('downloads'):
        os.makedirs('downloads')
    main()
