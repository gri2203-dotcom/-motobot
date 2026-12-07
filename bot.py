import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

# ====== ВСТАВЬ СВОЙ ТОКЕН ВМЕСТО ЭТОГО ТЕКСТА ======
BOT_TOKEN = "9288888611:AAGsoZzBVzozJBJCH50Hso3Xu3xUeTCWCA0"
# ===================================================

MOTO_DATABASE = [
    {"name": "Yamaha MT-07", "min_budget": 700000, "max_budget": 1200000, "min_height": 165, "cooling": "жидкостное", "purpose": ["город", "трасса", "новичок"], "cc": 689},
    {"name": "Kawasaki Ninja 400", "min_budget": 450000, "max_budget": 750000, "min_height": 160, "cooling": "жидкостное", "purpose": ["город", "новичок", "спорт"], "cc": 399},
    {"name": "Honda CB500F", "min_budget": 550000, "max_budget": 900000, "min_height": 165, "cooling": "жидкостное", "purpose": ["город", "трасса", "новичок"], "cc": 471},
    {"name": "BMW G310R", "min_budget": 400000, "max_budget": 700000, "min_height": 160, "cooling": "жидкостное", "purpose": ["город", "новичок"], "cc": 313},
    {"name": "KTM Duke 390", "min_budget": 500000, "max_budget": 850000, "min_height": 170, "cooling": "жидкостное", "purpose": ["город", "спорт"], "cc": 373},
    {"name": "Royal Enfield Classic 350", "min_budget": 350000, "max_budget": 600000, "min_height": 165, "cooling": "воздушное", "purpose": ["город", "трасса", "круиз"], "cc": 349},
]

class MotoSearch(StatesGroup):
    budget = State()
    height = State()
    cooling = State()
    purpose = State()

def kb_main():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="🔍 Подобрать мотоцикл")],
        [KeyboardButton(text="ℹ️ Помощь")],
    ], resize_keyboard=True)

def kb_cancel():
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="❌ Отмена")]], resize_keyboard=True)

def kb_cooling():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="Жидкостное"), KeyboardButton(text="Воздушное")],
        [KeyboardButton(text="Не важно")],
        [KeyboardButton(text="❌ Отмена")],
    ], resize_keyboard=True)

def kb_purpose():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="Город"), KeyboardButton(text="Трасса")],
        [KeyboardButton(text="Спорт"), KeyboardButton(text="Круиз")],
        [KeyboardButton(text="Новичок")],
        [KeyboardButton(text="❌ Отмена")],
    ], resize_keyboard=True)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

@dp.message(Command("start"))
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "👋 Привет! Я помогу подобрать мотоцикл.\n\n"
        "Нажми «🔍 Подобрать мотоцикл», чтобы начать.",
        reply_markup=kb_main()
    )

@dp.message(Command("help"))
@dp.message(F.text == "ℹ️ Помощь")
async def cmd_help(message: Message):
    await message.answer(
        "🤖 Как я работаю:\n\n"
        "1. Бюджет 💰\n2. Рост 📏\n3. Охлаждение ❄️\n4. Цель 🎯\n\n"
        "Команды:\n/start /help /cancel"
    )

@dp.message(Command("cancel"))
@dp.message(F.text == "❌ Отмена")
async def cmd_cancel(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("❌ Отменено.", reply_markup=kb_main())

@dp.message(F.text == "🔍 Подобрать мотоцикл")
async def start_search(message: Message, state: FSMContext):
    await state.set_state(MotoSearch.budget)
    await message.answer("💰 Шаг 1 из 4\n\nВведи бюджет в рублях:\nНапример: 800000", reply_markup=kb_cancel())

@dp.message(MotoSearch.budget)
async def process_budget(message: Message, state: FSMContext):
    t = message.text.replace(" ", "").replace("₽", "").replace("р", "")
    if not t.isdigit():
        return await message.answer("⚠️ Введи число. Например: 800000")
    b = int(t)
    if b < 50000 or b > 10000000:
        return await message.answer("⚠️ Бюджет от 50 000 до 10 000 000 ₽")
    await state.update_data(budget=b)
    await state.set_state(MotoSearch.height)
    await message.answer("📏 Шаг 2 из 4\n\nВведи рост в см:\nНапример: 175", reply_markup=kb_cancel())

@dp.message(MotoSearch.height)
async def process_height(message: Message, state: FSMContext):
    t = message.text.replace("см", "").replace("cm", "").strip()
    if not t.isdigit():
        return await message.answer("⚠️ Введи число. Например: 175")
    h = int(t)
    if h < 140 or h > 220:
        return await message.answer("⚠️ Рост от 140 до 220 см")
    await state.update_data(height=h)
    await state.set_state(MotoSearch.cooling)
    await message.answer("❄️ Шаг 3 из 4\n\nВыбери охлаждение:", reply_markup=kb_cooling())

@dp.message(MotoSearch.cooling)
async def process_cooling(message: Message, state: FSMContext):
    t = message.text.lower()
    if t not in ["жидкостное", "воздушное", "не важно"]:
        return await message.answer("⚠️ Выбери с клавиатуры.", reply_markup=kb_cooling())
    await state.update_data(cooling=t)
    await state.set_state(MotoSearch.purpose)
    await message.answer("🎯 Шаг 4 из 4\n\nВыбери цель:", reply_markup=kb_purpose())

@dp.message(MotoSearch.purpose)
async def process_purpose(message: Message, state: FSMContext):
    t = message.text.lower()
    if t not in ["город", "трасса", "спорт", "круиз", "новичок"]:
        return await message.answer("⚠️ Выбери с клавиатуры.", reply_markup=kb_purpose())
    await state.update_data(purpose=t)
    d = await state.get_data()
    res = []
    for m in MOTO_DATABASE:
        if m["min_budget"] > d["budget"]: continue
        if m["min_height"] > d["height"]: continue
        if d["cooling"] != "не важно" and m["cooling"] != d["cooling"]: continue
        if d["purpose"] not in m["purpose"]: continue
        res.append(m)
    res.sort(key=lambda x: x["cc"])
    if not res:
        await message.answer("😔 Ничего не найдено. Попробуй изменить критерии.", reply_markup=kb_main())
    else:
        txt = f"🏍️ Найдено: {len(res)}\n\n"
        for i, m in enumerate(res, 1):
            txt += f"{i}. {m['name']}\n   {m['cc']} см³ | {m['cooling']} | до {m['max_budget']} ₽\n\n".replace(",", " ")
        txt += "Хочешь ещё? Нажми «🔍 Подобрать мотоцикл»"
        await message.answer(txt, reply_markup=kb_main())
    await state.clear()

async def main():
    print("🚀 Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
