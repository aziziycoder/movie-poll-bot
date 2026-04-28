from loader import bot
from telebot.types import Message, CallbackQuery
from telebot.asyncio_filters import StateFilter
from states.survey import SurveyStates
from utils.db_api.db import db
from keyboards.inline.survey_keyboards import get_confirm_keyboard, get_cancel_keyboard
import re


# So'rovnomani boshlash
@bot.message_handler(commands=['survey'])
async def start_survey(message: Message):
    """So'rovnomani boshlash"""
    user_id = message.from_user.id
    
    await bot.set_state(user_id, SurveyStates.full_name)
    await bot.send_message(
        chat_id=message.chat.id,
        text="👋 So'rovnomaga xush kelibsiz!\n\n"
             "🔹 Iltimos, ism va familyangizni kiriting:",
        reply_markup=get_cancel_keyboard()
    )


# Ism familya qabul qilish
@bot.message_handler(state=SurveyStates.full_name)
async def get_full_name(message: Message):
    """Ism familyani qabul qilish"""
    user_id = message.from_user.id
    full_name = message.text.strip()
    
    if len(full_name) < 2:
        await bot.send_message(
            chat_id=message.chat.id,
            text="❌ Ism va familya juda qisqa. Iltimos, qayta kiritib ko'ring."
        )
        return
    
    # Telephone number state ga o'tish
    await bot.set_state(user_id, SurveyStates.phone_number)
    
    # Ma'lumotlarni vaqtincha saqlab qo'yish uchun context ga o'tkazamiz
    async with bot.retrieve_data(user_id) as data:
        data['full_name'] = full_name
    
    await bot.send_message(
        chat_id=message.chat.id,
        text="✅ Rahmat!\n\n"
             "🔹 Endi telefon raqamingizni kiriting (misol: +998901234567):",
        reply_markup=get_cancel_keyboard()
    )


# Telefon raqam qabul qilish
@bot.message_handler(state=SurveyStates.phone_number)
async def get_phone_number(message: Message):
    """Telefon raqamni qabul qilish"""
    user_id = message.from_user.id
    phone_number = message.text.strip()
    
    # Telefon raqamni tekshirish
    if not re.match(r'^\+?998\d{9}$|^\d{10,13}$', phone_number.replace('-', '').replace(' ', '')):
        await bot.send_message(
            chat_id=message.chat.id,
            text="❌ Noto'g'ri telefon raqam. Iltimos, qayta kiritib ko'ring.\n"
                 "(Misol: +998901234567 yoki 901234567)"
        )
        return
    
    # Age state ga o'tish
    await bot.set_state(user_id, SurveyStates.age)
    
    async with bot.retrieve_data(user_id) as data:
        data['phone_number'] = phone_number
    
    await bot.send_message(
        chat_id=message.chat.id,
        text="✅ Rahmat!\n\n"
             "🔹 Endi yoshingizni kiriting (misol: 15):",
        reply_markup=get_cancel_keyboard()
    )


# Yosh qabul qilish
@bot.message_handler(state=SurveyStates.age)
async def get_age(message: Message):
    """Yoshni qabul qilish"""
    user_id = message.from_user.id
    
    try:
        age = int(message.text.strip())
        if age < 5 or age > 120:
            await bot.send_message(
                chat_id=message.chat.id,
                text="❌ Yosh 5 dan 120 gacha bo'lishi kerak. Iltimos, qayta kiritib ko'ring."
            )
            return
    except ValueError:
        await bot.send_message(
            chat_id=message.chat.id,
            text="❌ Yosh raqam bo'lishi kerak. Iltimos, qayta kiritib ko'ring."
        )
        return
    
    # Grade state ga o'tish
    await bot.set_state(user_id, SurveyStates.grade)
    
    async with bot.retrieve_data(user_id) as data:
        data['age'] = age
    
    await bot.send_message(
        chat_id=message.chat.id,
        text="✅ Rahmat!\n\n"
             "🔹 Endi sinfi kiriting (misol: 10-A, 11-B):",
        reply_markup=get_cancel_keyboard()
    )


# Sinf qabul qilish
@bot.message_handler(state=SurveyStates.grade)
async def get_grade(message: Message):
    """Sinfni qabul qilish"""
    user_id = message.from_user.id
    grade = message.text.strip()
    
    if len(grade) < 1:
        await bot.send_message(
            chat_id=message.chat.id,
            text="❌ Sinf bo'sh bo'lmasligi kerak. Iltimos, qayta kiritib ko'ring."
        )
        return
    
    # School state ga o'tish
    await bot.set_state(user_id, SurveyStates.school)
    
    async with bot.retrieve_data(user_id) as data:
        data['grade'] = grade
    
    await bot.send_message(
        chat_id=message.chat.id,
        text="✅ Rahmat!\n\n"
             "🔹 So'ngi savolimiz - maktabingizning nomini kiriting:",
        reply_markup=get_cancel_keyboard()
    )


# Maktab qabul qilish va tasdiqlash uchun so'rash
@bot.message_handler(state=SurveyStates.school)
async def get_school(message: Message):
    """Maktabni qabul qilish va tasdiqlash uchun so'rash"""
    user_id = message.from_user.id
    school = message.text.strip()
    
    if len(school) < 2:
        await bot.send_message(
            chat_id=message.chat.id,
            text="❌ Maktab nomi juda qisqa. Iltimos, qayta kiritib ko'ring."
        )
        return
    
    # Bazadan barcha ma'lumotlarni olish
    async with bot.retrieve_data(user_id) as data:
        full_name = data.get('full_name', '')
        phone_number = data.get('phone_number', '')
        age = data.get('age', 0)
        grade = data.get('grade', '')
        data['school'] = school
    
    # Tasdiqlash state ga o'tish
    await bot.set_state(user_id, SurveyStates.confirm)
    
    # Tasdiqlash uchun xabar jo'natish
    await bot.send_message(
        chat_id=message.chat.id,
        text="✅ Barcha ma'lumotlar to'plandi!\n\n"
             f"📋 <b>Kiritilgan ma'lumotlar:</b>\n"
             f"👤 Ism-Familya: <code>{full_name}</code>\n"
             f"📞 Telefon: <code>{phone_number}</code>\n"
             f"🎂 Yosh: <code>{age}</code>\n"
             f"📚 Sinf: <code>{grade}</code>\n"
             f"🏫 Maktab: <code>{school}</code>\n\n"
             f"<b>Tasdiqlaysizmi?</b>",
        parse_mode="HTML",
        reply_markup=get_confirm_keyboard()
    )


# Tasdiqlash callback
@bot.callback_query_handler(func=lambda call: call.data in ["confirm_yes", "confirm_no"])
async def process_confirm(call: CallbackQuery):
    """Tasdiqlash tugmasini qayta ishlash"""
    user_id = call.from_user.id
    
    if call.data == "confirm_yes":
        # Basaga saqlash
        async with bot.retrieve_data(user_id) as data:
            full_name = data.get('full_name', '')
            phone_number = data.get('phone_number', '')
            age = data.get('age', 0)
            grade = data.get('grade', '')
            school = data.get('school', '')
        
        success = db.add_user_survey(
            user_id=user_id,
            full_name=full_name,
            phone_number=phone_number,
            age=age,
            grade=grade,
            school=school
        )
        
        if success:
            await bot.edit_message_text(
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                text="✅ <b>So'rovnoma yakunlandi!</b>\n\n"
                     f"📋 <b>Saqlangan ma'lumotlar:</b>\n"
                     f"👤 Ism-Familya: <code>{full_name}</code>\n"
                     f"📞 Telefon: <code>{phone_number}</code>\n"
                     f"🎂 Yosh: <code>{age}</code>\n"
                     f"📚 Sinf: <code>{grade}</code>\n"
                     f"🏫 Maktab: <code>{school}</code>\n\n"
                     f"Rahmat, ma'lumot bazada saqlandi! ✨",
                parse_mode="HTML"
            )
        else:
            await bot.edit_message_text(
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                text="❌ Xatolik yuz berdi. Ma'lumot bazada saqlanmadi. Iltimos, keyinroq qayta urinib ko'ring."
            )
        
        # State ni tozalash
        await bot.delete_state(user_id)
        
    elif call.data == "confirm_no":
        # O'zgartirish uchun ism-familya holatiga qaytarish
        await bot.set_state(user_id, SurveyStates.full_name)
        await bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text="🔄 <b>O'zgartirish uchun qadim-qadim qayta boshlaylik.</b>\n\n"
                 "🔹 Ism va familyangizni qayta kiriting:",
            parse_mode="HTML",
        )


# Bekor qilish callback
@bot.callback_query_handler(func=lambda call: call.data == "survey_cancel")
async def cancel_survey(call: CallbackQuery):
    """So'rovnomani bekor qilish"""
    user_id = call.from_user.id
    
    await bot.delete_state(user_id)
    
    await bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text="❌ <b>So'rovnoma bekor qilindi!</b>\n\n"
             "Agar qayta boshlashni xohlasangiz, /start buyrug'ini kiriting.",
        parse_mode="HTML"
    )

bot.add_custom_filter(StateFilter(bot))