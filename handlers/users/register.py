import os
import re

from aiogram import F, types
from aiogram.filters import Command, or_f, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardRemove

from filters.private_message import PrivateMessageFilter
from keyboards.inline import getPhoneMarkup
from loader import dp
from states import RegisterStatesGroup


# Regex patterns
EMAIL_REGEX = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

PHONE_REGEX = (
    r"^\+?[(]?[0-9]{3}[)]?[-\s.]?"
    r"[0-9]{3}[-\s.]?[0-9]{4,6}$"
)


# Start command
@dp.message(PrivateMessageFilter(), or_f(F.text == "hello", Command("hello", "hi")))
async def hello_handler(message: types.Message):
    await message.answer("Hello!")


# Registration start
@dp.message(PrivateMessageFilter(), Command("register"))
async def register_handler(message: types.Message, state: FSMContext):
    await state.clear()

    await message.answer("Ism-familiyangizni yuboring:")

    await state.set_state(RegisterStatesGroup.fullname)


# Fullname
@dp.message(StateFilter(RegisterStatesGroup.fullname), F.text)
async def send_fullname_handler(message: types.Message, state: FSMContext):
    fullname = message.text.strip()

    if len(fullname) < 3:
        await message.answer("Ism-familiyangizni to‘liq kiriting.")
        return

    await state.update_data(fullname=fullname)

    await message.answer("Endi email manzilingizni yuboring:")

    await state.set_state(RegisterStatesGroup.email)


# Email
@dp.message(StateFilter(RegisterStatesGroup.email), F.text)
async def send_email_handler(message: types.Message, state: FSMContext):
    email = message.text.strip()

    if not re.fullmatch(EMAIL_REGEX, email):
        await message.answer(
            "Email manzilingiz noto‘g‘ri.\n"
            "Masalan: example@gmail.com"
        )
        return

    await state.update_data(email=email)

    await message.answer(
        "Telefon raqamingizni tugma orqali yuboring "
        "yoki qo‘lda kiriting:",
        reply_markup=await getPhoneMarkup()
    )

    await state.set_state(RegisterStatesGroup.phone)


# Phone via text
@dp.message(
    StateFilter(RegisterStatesGroup.phone),
    F.text.regexp(PHONE_REGEX)
)
async def send_phone_handler(message: types.Message, state: FSMContext):
    phone = message.text.strip()

    await state.update_data(phoneNumber=phone)

    await message.answer(
        "Rasmingizni Document (File) ko‘rinishida yuboring.",
        reply_markup=ReplyKeyboardRemove()
    )

    await state.set_state(RegisterStatesGroup.photo)


# Phone via contact
@dp.message(StateFilter(RegisterStatesGroup.phone), F.contact)
async def send_contact_handler(message: types.Message, state: FSMContext):
    phone = message.contact.phone_number

    await state.update_data(phoneNumber=phone)

    await message.answer(
        "Rasmingizni Document (File) ko‘rinishida yuboring.",
        reply_markup=ReplyKeyboardRemove()
    )

    await state.set_state(RegisterStatesGroup.photo)


# Photo via Document
@dp.message(StateFilter(RegisterStatesGroup.photo), F.document)
async def send_photo_handler(message: types.Message, state: FSMContext):
    document = message.document

    # Faqat rasm fayllarini qabul qilish
    if not document.mime_type or not document.mime_type.startswith("image/"):
        await message.answer(
            "⚠️ Bu rasm fayli emas!\n"
            "Iltimos, rasmni Document (File) ko‘rinishida yuboring."
        )
        return

    # Filename va extension
    filename = document.file_name or f"{document.file_unique_id}"
    extension = os.path.splitext(filename)[1]

    # Papka yaratish
    os.makedirs("photos", exist_ok=True)

    # Fayl manzili
    photo_path = os.path.join("photos", filename)

    # Bir xil nomli fayl mavjud bo‘lsa, almashtirmaslik
    if os.path.exists(photo_path):
        name, ext = os.path.splitext(filename)
        filename = f"{name}_{document.file_unique_id}{ext}"
        photo_path = os.path.join("photos", filename)

    # Faylni yuklab olish
    await message.bot.download(
        document.file_id,
        destination=photo_path
    )

    # FSM ma'lumotlariga saqlash
    await state.update_data(photo=photo_path)

    data = await state.get_data()

    # Ro‘yxatdan o‘tish natijasi
    await message.answer(
        "✅ Ro‘yxatdan o‘tish muvaffaqiyatli yakunlandi!\n\n"
        f"👤 Ism-familiya: {data['fullname']}\n"
        f"📧 Email: {data['email']}\n"
        f"📱 Telefon: {data['phoneNumber']}\n"
        f"📁 Fayl nomi: {filename}\n"
        f"📌 Kengaytmasi: {extension}"
    )

    # Rasmni qayta yuborish
    await message.answer_document(
        document=types.FSInputFile(photo_path),
        caption="Siz yuborgan rasm."
    )

    # FSM tozalash
    await state.clear()


# Photo as regular image warning
@dp.message(StateFilter(RegisterStatesGroup.photo), F.photo)
async def invalid_photo_handler(message: types.Message):
    await message.answer(
        "⚠️ Siz rasmni Photo ko‘rinishida yubordingiz.\n\n"
        "Iltimos, rasmni Document (File) sifatida yuboring.\n\n"
        "📎 Buning uchun:\n"
        "1. Fayl biriktirish tugmasini bosing.\n"
        "2. Rasmni tanlang.\n"
        "3. Rasmni Document/File sifatida yuboring."
    )


# Other invalid inputs
@dp.message(StateFilter(RegisterStatesGroup.photo))
async def invalid_photo_input_handler(message: types.Message):
    await message.answer(
        "Iltimos, rasm faylini Document (File) ko‘rinishida yuboring."
    )


# Invalid email input
@dp.message(StateFilter(RegisterStatesGroup.email))
async def invalid_email_handler(message: types.Message):
    await message.answer(
        "Iltimos, email manzilingizni matn ko‘rinishida yuboring."
    )


# Invalid phone input
@dp.message(StateFilter(RegisterStatesGroup.phone))
async def invalid_phone_handler(message: types.Message):
    await message.answer(
        "Telefon raqamini to‘g‘ri formatda kiriting.\n"
        "Masalan: +998901234567"
    )