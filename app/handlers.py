from aiogram import F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery, InputFile, FSInputFile

from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State

import app.keyboards as kb
from app.middlewares import TestMiddleware
import app.texts as tx
import images as img

router = Router()

# router.message.outer_middleware(TestMiddleware())
#
# class StateMashine(StatesGroup):
#     name = State()
#     number = State()

@router.message(CommandStart())
async def start_handler(message: Message):

    # user_id = message.from_user.id
    # user_username = message.from_user.username
    user_firstname = message.from_user.first_name
    # user_lastname = message.from_user.last_name

    if message.chat.type == "private":
        await message.answer(text=tx.HelloMessage(firstname=user_firstname),
                             reply_markup=kb.StartKeyboard(),
                             parse_mode="html"
        )

@router.message(Command("help"))
async  def help_handler(message: Message):
    await message.answer(text=tx.HelpMessage(),
                         parse_mode="html"
    )

@router.message(F.text == "Вопросы ❓")
async def button1(msg: Message):
    await msg.answer(text=tx.QuestionsMessage(),
                     reply_markup=kb.QuestionsKeyboard(),
                     parse_mode="html"
    )

@router.message(F.text == "Презентация 📊")
async def button2_1(msg: Message):
    await msg.answer_document(
        document=FSInputFile("files/Presentation.pdf"),
        caption=tx.Presentation(),
        parse_mode="html"
    )

@router.message(F.text == "Тест 🎓")
async def button2_2(msg: Message):
    await msg.answer_photo(
        photo=FSInputFile("images/Test.jpg"),
        caption=tx.Test(),
        reply_markup=kb.TestKeyboard(),
        parse_mode="html"
    )

@router.message(F.text == "Контакты 👥")
async def button3_1(msg: Message):
    await msg.answer(text=tx.Contacts(),
                     parse_mode="html"
    )

@router.message(F.text == "О нас ℹ️")
async def button3_2(msg: Message):
    await msg.answer_photo(
        photo=FSInputFile("images/AboutUs.jpg"),
        caption=tx.AboutUs(),
        parse_mode="html"
    )

@router.callback_query()
async def ComposeNeural(callback: CallbackQuery):
    await callback.message.delete()
    if callback.data == "question_1":
        await callback.message.answer_photo(
            photo=FSInputFile("images/question_1.jpg")
        )
    elif callback.data == "question_2":
        await callback.message.answer_photo(
            photo=FSInputFile("images/question_2.jpg")
        )
    elif callback.data == "question_3":
        await callback.message.answer_photo(
            photo=FSInputFile("images/question_3.jpg")
        )
    elif callback.data == "question_4":
        await callback.message.answer_photo(
            photo=FSInputFile("images/question_4.jpg")
        )
    elif callback.data == "question_5":
        await callback.message.answer_photo(
            photo=FSInputFile("images/question_5.jpg")
        )
    elif callback.data == "question_6":
        await callback.message.answer_photo(
            photo=FSInputFile("images/question_6.jpg")
        )
    elif callback.data == "question_7":
        await callback.message.answer_photo(
            photo=FSInputFile("images/question_7.jpg")
        )
    elif callback.data == "question_8":
        await callback.message.answer_photo(
            photo=FSInputFile("images/question_8_1.jpg")
        )
        await callback.message.answer_photo(
            photo=FSInputFile("images/question_8_2.jpg")
        )
    elif callback.data == "question_9":
        await callback.message.answer_photo(
            photo=FSInputFile("images/question_9.jpg")
        )
    elif callback.data == "question_10":
        await callback.message.answer_photo(
            photo=FSInputFile("images/question_10.jpg")
        )
    elif callback.data == "question_11":
        await callback.message.answer_photo(
            photo=FSInputFile("images/question_11.jpg")
        )
    await callback.message.answer(
        text=tx.QuestionsMessage(),
        reply_markup=kb.QuestionsKeyboard(),
        parse_mode="html"
    )

# @router.message(F.text == "How are you?") # Обработка сообщений от пользователя вида "..."
# async  def hay(message: Message):
#     await message.answer(text="OK!")
#
# @router.message(F.photo) # Обработка картинок от пользователя
# async  def get_photo_ID(message: Message):
#     await message.answer(text=f"ID photo: {message.photo[-1].file_id}")
#
# @router.message(Command("get_photo"))
# async  def get_photo_handler(message: Message):
#     await message.answer_photo(photo = "AgACAgIAAxkBAAMWaRl-VpNKHInyz1eTndZkhYbbn3AAAhEPaxsTFchIblQF69YxpFMBAAMCAAN5AAM2BA", caption = "Линал")
#
# @router.message(Command("get_id"))
# async def get_id_handler(message: Message):
#     await message.reply(text=f"Your ID: {message.from_user.id}\nName: {message.from_user.first_name}\n")

# @router.message(Command("get_cars"))
# async  def get_cars_handler(message: Message):
#     await message.answer(text="Cars:", reply_markup=await kb.inline_cars())

# @router.message(Command("reg"))
# async def reg_one(message: Message, state: FSMContext):
#     await state.set_state(StateMashine.name)
#     await message.answer(text="Enter your name")
#
# @router.message(StateMashine.name)
# async def reg_two(message: Message, state: FSMContext):
#     await state.update_data(name=message.text)
#     await state.set_state(StateMashine.number)
#     await message.answer(text="Enter your number")
#
# @router.message(StateMashine.number)
# async def reg_finish(message: Message, state: FSMContext):
#     await state.update_data(number=message.text)
#     data = await state.get_data()
#     await message.answer(text=f"Thanks, registration is finished\nName: {data["name"]}\nNumber: {data["number"]}")
#     await state.clear()