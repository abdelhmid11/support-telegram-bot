from telegram import Update, Bot
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
import logging

# إعدادات البوت
TOKEN = '7620932206:AAFIBEy2rBKcyoKrhbhXgyUh2hr4wxzV8AQ'
ADMIN_ID = 6426666468  # ID الأدمن

# لحفظ المستخدمين اللي تم إرسال رسالة ترحيب لهم
welcomed_users = set()

# إعداد اللوج للتصحيح
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

def start(update: Update, context: CallbackContext):
    user_id = update.message.chat_id
    if user_id not in welcomed_users:
        welcomed_users.add(user_id)
        update.message.reply_text("👋 أهلاً بك! يرجى شرح مشكلتك وسيتم الرد عليك في أقرب وقت.\n🕋 استثمر وقتك بالصلاة على النبي ﷺ")
    else:
        update.message.reply_text("✅ تم بدء المحادثة من قبل، يمكنك إرسال رسالتك الآن.")

def handle_message(update: Update, context: CallbackContext):
    user = update.message.from_user
    user_id = update.message.chat_id
    text = update.message.text

    if user_id == ADMIN_ID and text.startswith('/رد '):
        try:
            parts = text.split(' ', 2)
            target_user_id = int(parts[1])
            reply_message = parts[2]
            context.bot.send_message(chat_id=target_user_id, text=f"📩 رد الإدارة:\n{reply_message}")
            update.message.reply_text("✅ تم إرسال الرد بنجاح.")
        except:
            update.message.reply_text("❌ تأكد من استخدام الأمر بالشكل الصحيح:\n/رد [ID] [الرسالة]")
    else:
        context.bot.send_message(chat_id=ADMIN_ID,
                                 text=f"📥 رسالة جديدة من: {user.first_name} (@{user.username})\n🆔 ID: {user_id}\n\n💬 {text}")
        update.message.reply_text("✔️ تم استلام رسالتك وسيتم الرد عليك قريبًا بإذن الله.")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))

    print("✅ البوت شغال...")
    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
