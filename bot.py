from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

LINK = "https://provided-customized-scripting-appear.trycloudflare.com"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"سڵاو! فەرموو ئەمەش لینکەکە:\n{LINK}")

if __name__ == '__main__':
    app = ApplicationBuilder().token("YOUR_TOKEN_HERE").build()
    app.add_handler(CommandHandler("start", start))
    print("Bot is running...")
    app.run_polling()