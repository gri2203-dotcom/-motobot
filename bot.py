import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

# ====== ТОКЕН ======
BOT_TOKEN = "9288888611:AAEVpbBfbhVV5StayyKd_fZ5p2D5V0y78nM"
# ===================

MOTO_DATABASE = [
    {"name": "Yamaha MT-07", "min_budget": 700000, "max_budget": 1200000, "min_height": 165, "cooling": "жидкостное", "purpose": ["город", "трасса", "новичок"], "cc": 689, "moto_type": "нейкед", "transmission": "механика"},
    {"name": "Kawasaki Ninja 400", "min_budget": 450000, "max_budget": 750000, "min_height": 160, "cooling": "жидкостное", "purpose": ["город", "новичок", "спорт"], "cc": 399, "moto_type": "спорт", "transmission": "механика"},
    {"name": "Honda CB500F", "min_budget": 550000, "max_budget": 900000, "min_height": 165, "cooling": "жидкостное", "purpose": ["город", "трасса", "новичок"], "cc": 471, "moto_type": "нейкед", "transmission": "механика"},
    {"name": "BMW G310R", "min_budget": 400000, "max_budget": 700000, "min_height": 160, "cooling": "жидкостное", "purpose": ["город", "новичок"], "cc": 313, "moto_type": "нейкед", "transmission": "механика"},
    {"name": "KTM Duke 390", "min_budget": 500000, "max_budget": 850000, "min_height": 170, "cooling": "жидкостное", "purpose": ["город", "спорт"], "cc": 373, "moto_type": "нейкед", "transmission": "механика"},
    {"name": "Royal Enfield Classic 350", "min_budget": 350000, "max_budget": 600000, "min_height": 165, "cooling": "воздушное", "purpose": ["город", "трасса", "круиз"], "cc": 349, "moto_type": "чоппер", "transmission": "механика"},
    # Добавил пару мотоциклов для новых критериев
    {"name": "Honda NC750X", "min_budget": 800000, "max_budget": 1300000, "min_height": 170, "cooling": "жидкостное", "purpose": ["город", "трасса", "круиз"], "cc": 745, "moto_type": "эндуро/турист", "transmission": "автомат"},
    {"name": "CFMOTO 300NK", "min_budget": 300000, "max_budget": 450000, "min_height": 165, "cooling": "жидкостное", "purpose": ["город", "новичок"], "cc": 292, "moto_type": "нейкед", "transmission": "механика"},
    {"name": "Regulmoto Sport 003", "min_budget": 150000, "max_budget": 250000, "min_height": 160, "cooling": "воздушное", "purpose": ["город", "новичок"], "cc": 250, "moto_type": "спорт", "transmission": "механика"}
]

class MotoSearch(StatesGroup):
    budget = State()
    height = State()
    cooling = State()
    purpose = State()
    moto_type = State()
    transmission = State()

# --- Клавиатуры ---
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

def kb_moto_type():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="Спорт"), KeyboardButton(text="Нейкед")],
        [KeyboardButton(text="Чоппер"), KeyboardButton(text="Эндуро/Турист")],
        [KeyboardButton(text="Не важно")],
        [KeyboardButton(text="❌ Отмена")],
    ], resize_keyboard=True)

def kb_transmission():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="Механика"), KeyboardButton(text="Автомат")],
        [KeyboardButton(text="Не важно")],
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
        "1. Бюджет 💰\n2. Рост 📏\n3. Охлаждение ❄️\n4. Цель 🎯\n5. Тип 🏍️\n6. Коробка ⚙️\n\n"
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
    await message.answer("💰 Шаг 1 из 6\n\nВведи бюджет в рублях:\nНапример: 800000", reply_markup=kb_cancel())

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
    await message.answer("📏 Шаг 2 из 6\n\nВведи рост в см:\nНапример: 175", reply_markup=kb_cancel())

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
    await message.answer("❄️ Шаг 3 из 6\n\nВыбери охлаждение:", reply_markup=kb_cooling())

@dp.message(MotoSearch.cooling)
async def process_cooling(message: Message, state: FSMContext):
    t = message.text.lower()
    if t not in ["жидкостное", "воздушное", "не важно"]:
        return await message.answer("⚠️ Выбери с клавиатуры.", reply_markup=kb_cooling())
    await state.update_data(cooling=t)
    await state.set_state(MotoSearch.purpose)
    await message.answer("🎯 Шаг 4 из 6\n\nВыбери цель:", reply_markup=kb_purpose())

@dp.message(MotoSearch.purpose)
async def process_purpose(message: Message, state: FSMContext):
    t = message.text.lower()
    if t not in ["город", "трасса", "спорт", "круиз", "новичок"]:
        return await message.answer("⚠️ Выбери с клавиатуры.", reply_markup=kb_purpose())
    await state.update_data(purpose=t)
    await state.set_state(MotoSearch.moto_type)
    await message.answer("🏍️ Шаг 5 из 6\n\nВыбери тип мотоцикла:", reply_markup=kb_moto_type())

@dp.message(MotoSearch.moto_type)
async def process_moto_type(message: Message, state: FSMContext):
    t = message.text.lower()
    if t not in ["спорт", "нейкед", "чоппер", "эндуро/турист", "не важно"]:
        return await message.answer("⚠️ Выбери с клавиатуры.", reply_markup=kb_moto_type())
    await state.update_data(moto_type=t)
    await state.set_state(MotoSearch.transmission)
    await message.answer("⚙️ Шаг 6 из 6\n\nВыбери тип коробки передач:", reply_markup=kb_transmission())

@dp.message(MotoSearch.transmission)
async def process_transmission(message: Message, state: FSMContext):
    t = message.text.lower()
    if t not in ["механика", "автомат", "не важно"]:
        return await message.answer("⚠️ Выбери с клавиатуры.", reply_markup=kb_transmission())
    
    await state.update_data(transmission=t)
    d = await state.get_data()
    res = []
    
    for m in MOTO_DATABASE:
        if m["min_budget"] > d["budget"]: continue
        if m["min_height"] > d["height"]: continue
        if d["cooling"] != "не важно" and m["cooling"] != d["cooling"]: continue
        if d["purpose"] not in m["purpose"]: continue
        if d["moto_type"] != "не важно" and m["moto_type"] != d["moto_type"]: continue
        if d["transmission"] != "не важно" and m["transmission"] != d["transmission"]: continue
        res.append(m)
        
    res.sort(key=lambda x: x["cc"])
    
    if not res:
        await message.answer("😔 Ничего не найдено. Попробуй изменить критерии.", reply_markup=kb_main())
    else:
        txt = f"🏍️ Найдено: {len(res)}\n\n"
        for i, m in enumerate(res, 1):
            avito_link = f"https://www.avito.ru/all/mototsikly?q={m['name'].replace(' ', '+')}"
            txt += f"{i}. {m['name']}\n   {m['cc']} см³ | {m['cooling']} | {m['moto_type']} | {m['transmission']} | до {m['max_budget']} ₽\n"
            txt += f"   👉 <a href='{avito_link}'>Найти на Авито</a>\n\n".replace(",", " ")
        txt += "Хочешь ещё? Нажми «🔍 Подобрать мотоцикл»"
        await message.answer(txt, reply_markup=kb_main(), parse_mode="HTML")
    await state.clear()

async def main():
    print("🚀 Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
