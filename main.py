import os, urllib.parse, threading
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("TOKEN")
UPI_ID = "9315756978@fam"
ADMIN_ID = 6526086206

web = Flask(__name__)
@web.route("/")
def home():
    return "Bot chal raha hai"

def run_web():
    web.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🔥 ROLEX SERVER HACK - ₹79", callback_data="buy")]]
    await update.message.reply_text("Welcome to ROLEX_MODZZ Rokex New Server Hack is Here Only ₹79 me", reply_markup=InlineKeyboardMarkup(keyboard))

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "buy":
        upi_link = f"upi://pay?pa={UPI_ID}&pn=ROLEX_MODZZ&am=79&cu=INR"
        qr_url = "https://api.qrserver.com/v1/create-qr-code/?size=500x500&data=" + urllib.parse.quote(upi_link)
        await query.message.reply_photo(photo=qr_url, caption=f"QR scan karke ₹79 payment karo\n\nYa is UPI par bhejo:\n`{UPI_ID}`\n\nPayment ke baad screenshot yahi bhejo.", parse_mode="Markdown")

async def screenshot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await context.bot.send_photo(chat_id=ADMIN_ID, photo=update.message.photo[-1].file_id, caption=f"💰 Naya Payment Screenshot!\n\nNaam: {user.first_name}\nUsername: @{user.username}\nID: {user.id}")
    await update.message.reply_text("✅ Screenshot mil gaya!\nCheck karke thodi der me bhej dunga.")

threading.Thread(target=run_web).start()
app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.add_handler(MessageHandler(filters.PHOTO, screenshot))
print("Bot chal gaya")
app.run_polling()
