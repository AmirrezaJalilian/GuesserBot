from telegram.ext import ApplicationBuilder,CommandHandler,CallbackQueryHandler,ConversationHandler,MessageHandler,filters

from command.start import start,register,username,confirm,USERNAME,CONFIRM
from command.guess import guess
from command.mycarts import mycarts
from command.giftcart import giftcart

from warnings import filterwarnings
from telegram.warnings import PTBUserWarning
filterwarnings(action="ignore", message=r".*CallbackQueryHandler", category=PTBUserWarning)

TOKEN = ""

def main():
    
    app = ApplicationBuilder().token(TOKEN).build()
    
    app.add_handler(CommandHandler('start',start))
    app.add_handler(CommandHandler('guess',guess))
    app.add_handler(CommandHandler('mycarts',mycarts))
    app.add_handler(CommandHandler('giftcart',giftcart))
        
    conv_handler = ConversationHandler(
        entry_points=[CallbackQueryHandler(register,pattern="^register_btn$")],
        states={
            USERNAME: [MessageHandler(filters.TEXT,username)],
            CONFIRM: [CallbackQueryHandler(confirm,pattern="^confirm_btn$")]
        },
        fallbacks=[],
    )
    
    app.add_handler(conv_handler)
    
    app.run_polling()
    
if __name__ == "__main__":
    main()