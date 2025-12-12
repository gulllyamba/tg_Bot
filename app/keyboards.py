from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

def StartKeyboard() :
    markup = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Вопросы ❓")],
            [KeyboardButton(text="Презентация 📊"), KeyboardButton(text="Тест 🎓")],
            [KeyboardButton(text="Контакты 👥"), KeyboardButton(text="О нас ℹ️")]
        ],
        resize_keyboard=True,
        input_field_placeholder="Выберите пункт меню."
    )
    return markup

def QuestionsKeyboard() :
    markup = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Что такое кадровое планирование?", callback_data="question_1")],
            [InlineKeyboardButton(text="Задачи кадрового планирования", callback_data="question_2")],
            [InlineKeyboardButton(text="Зачем бизнесу кадровое планирование?", callback_data="question_3")],
            [InlineKeyboardButton(text="Виды кадрового планирования", callback_data="question_4")],
            [InlineKeyboardButton(text="Методы кадрового планирования", callback_data="question_5")],
            [InlineKeyboardButton(text="Этапы кадрового планирования", callback_data="question_6")],
            [InlineKeyboardButton(text="Инструменты кадрового планирования", callback_data="question_7")],
            [InlineKeyboardButton(text="Как понять, сколько нужно сотрудников?", callback_data="question_8")],
            [InlineKeyboardButton(text="Проблемы кадрового планирования", callback_data="question_9")],
            [InlineKeyboardButton(text="Требования к кадровому планированию", callback_data="question_10")],
            [InlineKeyboardButton(text="Рекомендации", callback_data="question_11")],
        ]
    )
    return markup

def TestKeyboard() :
    markup = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Тест", url="https://docs.google.com/forms/d/e/1FAIpQLScTQ5tyPVQXm8coGOtkrf8GvtVf316ZOravMdtNhsDyKRO_ZA/viewform?usp=dialog")]
        ]
    )
    return markup

# cars = ["Tesla", "Toyota", "Mersedes"]
#
# async def inline_cars():
#      keybord = InlineKeyboardBuilder()
#      for car in cars:
#          keybord.add(InlineKeyboardButton(text=car, url="https://sky.pro/wiki/gamedev/biblioteki-c-dlya-sozdaniya-igr"))
#      return keybord.adjust(2).as_markup()