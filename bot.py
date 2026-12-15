
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters
)

TOKEN = os.environ["BOT_TOKEN"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("❤️ ترويج اللايكات", callback_data="likes")],
        [InlineKeyboardButton("👁️ ترويج المشاهدات", callback_data="views")],
        [InlineKeyboardButton("👥 جذب متابعين", callback_data="followers")],
        [InlineKeyboardButton("📊 تحليل الفيديو", callback_data="analysis")]
    ]

    await update.message.reply_text(
        "أهلاً بيك في TikTok Booster 🚀\nاختار الخدمة:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    services = {
        "likes": "❤️ ترويج اللايكات",
        "views": "👁️ ترويج المشاهدات",
        "followers": "👥 جذب متابعين",
        "analysis": "📊 تحليل الفيديو"
    }

    context.user_data["service"] = query.data

    await query.edit_message_text(
        f"اخترت: {services[query.data]}\n\n"
        "ابعت رابط فيديو TikTok العام."
    )

async def handle_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    link = update.message.text.strip()

    if "tiktok.com" not in link:
        await update.message.reply_text("من فضلك ابعت رابط TikTok صحيح.")
        return

    service = context.user_data.get("service")

    if not service:
        await update.message.reply_text("اكتب /start واختار الخدمة الأول.")
        return

    await update.message.reply_text(
        "✅ تم استلام الرابط!\n\n"
        "البوت جاهز لمساعدتك في تحسين الوصول "
        "وجذب جمهور حقيقي.\n\n"
        "ملحوظة: الترويج يحتاج ربطه بخدمة رسمية، "
        "ولا يتم ضخ لايكات أو متابعين آلياً."
    )

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text("تم إلغاء العملية. اكتب /start للبدء.")

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("cancel", cancel))
    app.add_handler(CallbackQueryHandler(buttons))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_link)
    )

    print("BOT IS RUNNING")
    app.run_polling()

if __name__ == "__main__":
    main()
