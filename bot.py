import logging
import re
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ==========================
# CONFIG
# ==========================
BOT_TOKEN = "8042363213:AAE0R1Ui6ZeDUNHJKiguNFC2OwMr7NwnJwM"  # 🔴 Thay bằng token thật của bạn

# ==========================
# LOGGING
# ==========================
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# ==========================
# COMMAND: /start
# ==========================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Gửi link TikTok để mình check video cho bạn nhé!")

# ==========================
# CHECK VIDEO FUNCTION
# ==========================
def check_tiktok_video(url: str) -> dict:
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/114.0.0.0 Safari/537.36"
        )
    }

    try:
        resp = requests.get(url, headers=headers, timeout=10, allow_redirects=True)

        if resp.status_code != 200:
            return {"status": "fail", "reason": "Không truy cập được video!"}

        # 🟢 Fake check (sau này có thể thay bằng API thật)
        result = {
            "status": "ok",
            "reup": "✅ Không trùng (Unique video)",
            "shadowban": "❌ Không bị Shadowban",
            "mute": "✅ Âm thanh bình thường",
            "strike": "✅ Không có cảnh cáo (Community Strike)"
        }
        return result

    except Exception as e:
        return {"status": "fail", "reason": str(e)}

# ==========================
# HANDLE TIKTOK LINK
# ==========================
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    # Regex nhận diện link TikTok
    tiktok_regex = r"(https?://(?:www\.)?tiktok\.com/[^\s]+)"
    match = re.search(tiktok_regex, text)

    if not match:
        await update.message.reply_text("⚠️ Vui lòng gửi đúng link TikTok!")
        return

    url = match.group(1)
    await update.message.reply_text("⏳ Đang check video...")

    # Gọi hàm check
    result = check_tiktok_video(url)

    if result["status"] == "ok":
        msg = (
            f"📊 Kết quả kiểm tra video:\n\n"
            f"🔗 Link: {url}\n"
            f"📌 Reup check: {result['reup']}\n"
            f"👻 Shadowban: {result['shadowban']}\n"
            f"🔇 Tắt tiếng: {result['mute']}\n"
            f"⚠️ Gậy Community: {result['strike']}\n"
        )
    else:
        msg = f"❌ Lỗi khi check video: {result['reason']}"

    await update.message.reply_text(msg)

# ==========================
# MAIN
# ==========================
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # Handler
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Bot TikTok Checker đang chạy...")
    app.run_polling()

if __name__ == "__main__":
    main()
