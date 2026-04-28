from telebot.states import State, StatesGroup

class SurveyStates(StatesGroup):
    """So'rovnoma FSM states"""
    full_name = State()          # Ism familya
    phone_number = State()       # Telefon raqam
    age = State()                # Yosh
    grade = State()              # Sinfi
    school = State()             # Maktabi
    confirm = State()            # Tasdiqlash uchun so'rash
