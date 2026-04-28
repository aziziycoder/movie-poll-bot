from loader import bot 
from telebot.types import Message
from states.survey import SurveyStates
from keyboards.inline.survey_keyboards import get_cancel_keyboard

@bot.message_handler(commands=['start'])
async def command_start(message: Message):
    """Botni boshlash va ro'yxatga olish jarayonini boshla"""
    user_id = message.from_user.id
    
    # Foydalanuvchiga xush kelibsiz xabari
    await bot.send_message(
        chat_id=message.chat.id,
        text=f"👋 Assalomu alaykum, {message.from_user.full_name}!\n\n"
             "🎬 Movie Poll Bot-ga xush kelibsiz!\n\n"
             "Ro'yxatga olinish uchun ba'zi ma'lumotlarni kiritishingiz kerak."
    )
    
    # Ro'yxatga olish jarayonini boshlash
    await bot.set_state(user_id, SurveyStates.full_name)
    await bot.send_message(
        chat_id=message.chat.id,
        text="👋 So'rovnomaga xush kelibsiz!\n\n"
             "🔹 Iltimos, ism va familyangizni kiriting:",
        reply_markup=get_cancel_keyboard()
    )
