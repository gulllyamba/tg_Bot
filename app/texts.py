from aiogram.utils.markdown import hlink

import config

def HelloMessage(firstname) :
    text = (f"👋 Привет, <b>{firstname}</b>. Добро пожаловать в «<b>Кадрик</b>»!\n\n")
    return text

def HelpMessage() :
    text = (f"<b>Не знаешь что делать?</b>\n\n"
            f"Прочитай раздел «<b>О нас</b>»! Там есть вся необходимая информация о боте.\n\n"
            f"<blockquote>❓ Если останутся вопросы, то можешь задать их администраторам лично</blockquote>\n\n"
            f"- @hwiowwu\n"
            f"- @firsov_artem\n"
            f"- @kupriyanovvaa"
            )
    return text

def QuestionsMessage() :
    text = (f"Вопросы")
    return text

def Presentation() :
    text = (f"📄 Презентация")
    return text

def Test() :
    text = (f"Для проверки полученных знаний вы можете пройти тест!")
    return text

def Contacts() :
    text = (f"<b>Наши контакты:</b>\n\n"
            f"- @hwiowwu\n"
            f"- @firsov_artem\n"
            f"- @kupriyanovvaa"
            )
    return text

def AboutUs() :
    text = (f"Знакомьтесь, «<b>Кадрик</b>» — это не просто бот, а ваш надежный помощник и эксперт по кадровому планированию. Мы создали его для тех, кто ценит время и хочет быстро получить качественные ответы на сложные вопросы по теме.\n\n"
            f"P.S. В презентации подробно объясняются все элементы темы. Советую её открыть и изучить. Это поможет при подготовке к тесту.\n\n"
            f"<blockquote>С «<b>Кадриком</b>» кадровое планирование становится понятным, структурированным и эффективным.</blockquote>"
           )
    return text