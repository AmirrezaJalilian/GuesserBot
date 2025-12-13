from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import ContextTypes

from database.user import *

USERNAME,CONFIRM = range(2)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    
    user = update.effective_user
    user_id = user.id
    photo_url = 'https://i.ibb.co/HTwTtfPQ/5ff2b5721c1c.jpg'
    
    if not existByUserId(user_id):
        msg = await update.effective_message.reply_photo(
            photo_url,
            f"⪧ Hello {user.mention_html()},\n   ♪ Welcome To GuesserBot :)\n\n ※ Click On The Below Button For Register ※",
            parse_mode='HTML',
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton(
                    "Register",
                    callback_data='register_btn'
                )]
            ])
        )
        context.user_data['start_msg_id'] = msg.id
        context.user_data['start_cmd_id'] = update.effective_message.id
    else:
        userdata = getUserByUserId(user_id)
        msg = await update.effective_message.reply_photo(
            photo_url,
            f"⪧ Hello {user.mention_html()},\n   ♪ Welcome Back To GuesserBot :)\n\n Your Info:\n  UserId: <code>{userdata['id']}</code>\n  UserName: <code>{userdata['username']}</code>\n  InvCartCounts: <code>{len(userdata['inventory'])}</code>\n\n ※ Click On The Below Buttons ※",
            parse_mode='HTML',
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton(
                    "Add To Group",
                    url='https://t.me/xDqztPie_bot?startgroup=true'
                )],
                [InlineKeyboardButton(
                    "Help",
                    callback_data='help_btn'
                )]
            ])
        )
        context.user_data['start_msg_id'] = msg.id

async def register(update: Update, context: ContextTypes.DEFAULT_TYPE):
    qwery = update.callback_query
    user = qwery.from_user
    
    user_id = user.id
    
    if existByUserId(user_id):
        return
    else:
        try:
            await context.bot.deleteMessage(user_id,context.user_data['start_msg_id'])
            await context.bot.deleteMessage(user_id,context.user_data['start_cmd_id'])
            msg = await context.bot.sendMessage(user_id,"⁜ Send A Special UserName For YourSelf ⁜")
            context.user_data['register_msg_id'] = msg.id
            return USERNAME
        except:
            msg = await context.bot.sendMessage(user_id,"⁜ Send A Special UserName For YourSelf ⁜")
            context.user_data['register_msg_id'] = msg.id
            return USERNAME
        
async def username(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    await update.message.delete()
        
    if existByUserName(user_message):
        msg = await update.effective_message.reply_text("This UserName Already Registered In Bot, Try Another UserName")
        context.user_data['register_msg_id'] = msg.id
    else:
        await context.bot.deleteMessage(update.effective_user.id,context.user_data['register_msg_id'])
        context.user_data['username'] = user_message
        msg = await update.effective_message.reply_text(
            f"Do You Confirm To Your UserName In Bot Be <b>{user_message}</b> Or No?",
            parse_mode='HTML',
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("Confirm",callback_data="confirm_btn")],
                [InlineKeyboardButton("No",callback_data='no_btn')]
            ])
        )
        context.user_data['username_msg_id'] = msg.id
        return CONFIRM
    
async def confirm(update: Update, context: ContextTypes.DEFAULT_TYPE):
    qwery = update.callback_query
    user = qwery.from_user
    user_id = user.id
    try:
        await context.bot.deleteMessage(user.id,context.user_data['username_msg_id'])
        addUser(user_id,context.user_data['username'])
        await start(update,context)
    except:
        addUser(user_id,context.user_data['username'])
        await start(update,context)