from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton


def get_confirm_keyboard():
    """Tasdiqlash uchun tugmalarni qaytarish"""
    keyboard = InlineKeyboardMarkup()
    keyboard.add(
        InlineKeyboardButton("✅ Tasdiqlash", callback_data="confirm_yes"),
        InlineKeyboardButton("❌ O'zgartirish", callback_data="confirm_no")
    )
    return keyboard


def get_cancel_keyboard():
    """Bekor qilish tugmasini qaytarish"""
    keyboard = InlineKeyboardMarkup()
    keyboard.add(
        InlineKeyboardButton("⛔ Bekor qilish", callback_data="survey_cancel")
    )
    return keyboard
