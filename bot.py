import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Assalam o Alaikum! Main aap ka bot hoon. Mujhe /start likha, main jawab de raha hoon.")

async def reply_all(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Aap ne likha: {update.message.text}")

def main():
    token = os.environ.get("BOT_TOKEN")
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_all))
    print("Bot chal raha hai...")
    app.run_polling()

if __name__ == "__main__":
    main()
