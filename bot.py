from telegram.ext import ApplicationBuilder,CommandHandler

from db import TOKEN
from command.start import start
from command.guess import guess
from command.mycarts import mycarts
from command.giftcart import giftcart

def main():
    
    app = ApplicationBuilder().token(TOKEN).build()
    
    app.add_handler(CommandHandler('start',start))
    app.add_handler(CommandHandler('guess',guess))
    app.add_handler(CommandHandler('mycarts',mycarts))
    app.add_handler(CommandHandler('giftcart',giftcart))
    
    app.run_polling()