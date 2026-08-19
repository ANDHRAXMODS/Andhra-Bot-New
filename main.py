import os
import random
import string
from threading import Thread
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# --- 24/7 రన్నింగ్ కోసం Flask Server ---
web_app = Flask('')

@web_app.route('/')
def home():
    return "Andhra X Mods Bot 24/7 Active లో ఉంది!"

def run_web():
    # Render ఇచ్చే PORT ని Auto గా తీసుకుంటుంది
    port = int(os.environ.get("PORT", 8080))
    web_app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run_web)
    t.daemon = True
    t.start()

# --- 1. మీ వివరాలు ---
# Render Environment Variable నుండి టోకెన్ తీసుకుంటుంది
BOT_TOKEN = os.getenv(
8774559490:AAFNXFPlV1zApBprSNgqj0wB86Wr2mpQNEU)
ADMIN_ID = 8444863668                                       # Admin Telegram ID
UPI_ID = "krishnavarapu@fam"                                 # FamPay UPI ID
PAYEE_NAME = "krishna varapu siva naga manikanta"           # మీ పేరు

# ⚠️ మీ FamPay QR Code Image Direct Link
QR_IMAGE_PATH_OR_URL = "https://i.imgur.com/8Q9Z9XX.png" 

# Direct UPI Payment Link
PAY_URL = f"upi://pay?pa={UPI_ID}&pn=krishna%20varapu%20siva%20naga%20manikanta&cu=INR"

# రాండమ్ కీ తయారీ
def generate_key():
    chars = string.ascii_uppercase + string.digits
    p1 = ''.join(random.choices(chars, k=4))
    p2 = ''.join(random.choices(chars, k=4))
    return f"AXM-{p1}-{p2}"

# /start కమాండ్
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id == ADMIN_ID:
        text = (
            "👑 **Andhra X Mods - Admin Panel**\n\n"
            "ఉచితంగా కీలు పొందే కమాండ్లు:\n"
            "🔹 `/genkey 1h` - 1 గంట కీ\n"
            "🔹 `/genkey 24h` - 24 గంటల కీ\n"
            "🔹 `/genkey 3d` - 3 రోజుల కీ\n"
            "🔹 `/genkey 7d` - 7 రోజుల కీ\n"
            "🔹 `/genkey 15d` - 15 రోజుల కీ\n"
            "🔹 `/genkey 365d` - 365 రోజుల కీ\n\n"
            "👤 **యూజర్‌కి కీ పంపడానికి:**\n"
            "👉 `/sendkey USER_ID TIME` (ఉదా: `/sendkey 987654321 24h`)"
        )
        await update.message.reply_text(text, parse_mode="Markdown")
    else:
        caption_text = (
            "👋 **Andhra X Mods Bot కి స్వాగతం!**\n\n"
            "💰 **మోడ్ కీస్ రేట్లు:**\n"
            "🔹 1 Hour: ₹35\n"
            "🔹 24 Hours: ₹100\n"
            "🔹 3 Days: ₹250\n"
            "🔹 7 Days: ₹600\n"
            "🔹 15 Days: ₹950\n"
            "🔹 365 Days: ₹5200\n\n"
            f"👤 **Name:** `{PAYEE_NAME}`\n"
            f"💳 **UPI ID:** `{UPI_ID}`\n\n"
            "📌 **పేమెంట్ చేసే విధానం:**\n"
            "1. పైన ఉన్న **QR Code** స్కాన్ చేసి లేదా కింద ఉన్న **💳 Direct UPI Pay** బటన్ క్లిక్ చేసి పే చేయండి.\n"
            "2. లేదా UPI ID ని కాపీ చేసుకొని మీ UPI App లో అమౌంట్ పంపండి.\n"
            "3. పేమెంట్ చేసిన **Screenshot** లేదా **UTR / Transaction ID** ని ఈ బాట్‌కే పంపండి.\n"
            "4. అడ్మిన్ వెరిఫై చేసి వెంటనే మీ కీ పంపుతారు!"
        )
        
        keyboard = [
            [InlineKeyboardButton("💳 Direct UPI Pay (Click Here)", url=PAY_URL)]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        try:
            await update.message.reply_photo(
                photo=QR_IMAGE_PATH_OR_URL,
                caption=caption_text,
                parse_mode="Markdown",
                reply_markup=reply_markup
            )
        except Exception as e:
            await update.message.reply_text(caption_text, parse_mode="Markdown", reply_markup=reply_markup)

# /genkey కమాండ్ (అడ్మిన్ కోసం)
async def genkey(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    
    if user_id != ADMIN_ID:
        await update.message.reply_text("❌ మీకు ఈ అనుమతి లేదు. దయచేసి పేమెంట్ చేసి కీ తీసుకోండి.")
        return

    if not context.args:
        await update.message.reply_text("⚠️ సమయం ఎంటర్ చేయండి! ఉదా: `/genkey 1h`, `/genkey 3d`", parse_mode="Markdown")
        return

    duration = context.args[0]
    new_key = generate_key()

    msg = (
        f"✅ **కొత్త కీ సిద్ధమైంది!**\n\n"
        f"🔑 **Key:** `{new_key}`\n"
        f"⏳ **Time:** {duration}\n"
        f"👤 **Type:** Admin Free Key"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

# /sendkey కమాండ్ (యూజర్‌కి కీ పంపడానికి)
async def sendkey(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id != ADMIN_ID:
        return

    if len(context.args) < 2:
        await update.message.reply_text("⚠️ సరిగ్గా టైప్ చేయండి! ఉదా: `/sendkey 987654321 24h`", parse_mode="Markdown")
        return

    target_user_id = int(context.args[0])
    duration = context.args[1]
    new_key = generate_key()

    try:
        await context.bot.send_message(
            chat_id=target_user_id,
            text=f"🎉 **మీ పేమెంట్ వెరిఫై అయింది!**\n\n🔑 **మీ Key:** `{new_key}`\n⏳ **సమయం:** {duration}\n\nధన్యవాదాలు!",
            parse_mode="Markdown"
        )
        await update.message.reply_text(f"✅ యూజర్ `{target_user_id}` కి కీ విజయవంతంగా వెళ్ళింది!", parse_mode="Markdown")
    except Exception as e:
        await update.message.reply_text(f"❌ కీ పంపడం కుదరలేదు. ఎర్రర్: {e}")

# యూజర్లు పంపే పేమెంట్ వివరాలను అడ్మిన్‌కి పంపే ఫంక్షన్
async def handle_payment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if user.id == ADMIN_ID:
        return

    admin_msg = (
        f"📩 **కొత్త పేమెంట్ నోటిఫికేషన్!**\n\n"
        f"👤 **పేరు:** {user.full_name} (@{user.username})\n"
        f"🆔 **User ID:** `{user.id}`\n\n"
        f"👉 ఈ యూజర్‌కి కీ ఇవ్వడానికి కింద ఉన్న కమాండ్‌ని కాపీ చేసి టైప్ చేయండి:\n"
        f"`/sendkey {user.id} 24h`"
    )
    
    if update.message.photo:
        await context.bot.send_photo(chat_id=ADMIN_ID, photo=update.message.photo[-1].file_id, caption=admin_msg, parse_mode="Markdown")
    else:
        await context.bot.send_message(chat_id=ADMIN_ID, text=f"{admin_msg}\n\n📝 **యూజర్ మెసేజ్:** {update.message.text}", parse_mode="Markdown")

    await update.message.reply_text("✅ మీ పేమెంట్ వివరాలు అడ్మిన్‌కి చేరాయి. సరిచూసిన తర్వాత త్వరలోనే మీకు కీ పంపబడుతుంది!")

# బాట్ స్టార్ట్ చేయడం
if __name__ == "__main__":
    keep_alive()
    
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("genkey", genkey))
    app.add_handler(CommandHandler("sendkey", sendkey))
    app.add_handler(MessageHandler(filters.PHOTO | filters.TEXT & ~filters.COMMAND, handle_payment))
    
    print("Andhra X Mods Bot 24/7 నిరంతరంగా రన్ అవుతోంది...")
    app.run_polling()
    
