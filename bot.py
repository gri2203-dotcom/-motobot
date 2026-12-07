import asyncio
import random
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

# ====== ТОКЕН ======
BOT_TOKEN = "9288888611:AAEVpbBfbhVV5StayyKd_fZ5p2D5V0y78nM"
# ===================

DATABASE = [
    # ================= МОТОЦИКЛЫ =================
    {"id": "m1", "type": "moto", "name": "Motoland XR 250", "min_budget": 180000, "max_budget": 280000, "cc": 250, "moto_type": "эндуро/турист", "transmission": "механика", "cooling": "воздушное", "purpose": ["город", "трасса", "круиз", "новичок"], "min_height": 165, "is_used": False, "min_year": 2021, "max_year": 2024, "fuel_system": "инжектор", "description": "Бюджетный китайский тур-эндуро."},
    {"id": "m2", "type": "moto", "name": "Regulmoto Sport 003", "min_budget": 150000, "max_budget": 250000, "cc": 250, "moto_type": "спорт", "transmission": "механика", "cooling": "воздушное", "purpose": ["город", "новичок"], "min_height": 160, "is_used": False, "min_year": 2020, "max_year": 2024, "fuel_system": "карбюратор", "description": "Самый бюджетный спорт для обучения."},
    {"id": "m3", "type": "moto", "name": "Voge 300 Rally", "min_budget": 350000, "max_budget": 450000, "cc": 292, "moto_type": "эндуро/турист", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "трасса", "круиз"], "min_height": 170, "is_used": False, "min_year": 2022, "max_year": 2024, "fuel_system": "инжектор", "description": "Современный китайский турист."},
    {"id": "m4", "type": "moto", "name": "CFMOTO 300NK", "min_budget": 300000, "max_budget": 450000, "cc": 292, "moto_type": "нейкед", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "новичок"], "min_height": 165, "is_used": False, "min_year": 2021, "max_year": 2024, "fuel_system": "инжектор", "description": "Китайский нейкед с TFT-дисплеем."},
    {"id": "m5", "type": "moto", "name": "Yamaha NMAX 155", "min_budget": 250000, "max_budget": 400000, "cc": 155, "moto_type": "скутер", "transmission": "автомат", "cooling": "жидкостное", "purpose": ["город", "новичок"], "min_height": 155, "is_used": True, "min_year": 2019, "max_year": 2024, "fuel_system": "инжектор", "description": "Лучший городской скутер."},
    {"id": "m6", "type": "moto", "name": "Kawasaki Ninja 400", "min_budget": 450000, "max_budget": 750000, "cc": 399, "moto_type": "спорт", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "новичок", "спорт"], "min_height": 160, "is_used": True, "min_year": 2018, "max_year": 2024, "fuel_system": "инжектор", "description": "Идеальный спорт для новичков."},
    {"id": "m7", "type": "moto", "name": "KTM Duke 390", "min_budget": 500000, "max_budget": 850000, "cc": 373, "moto_type": "нейкед", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "спорт"], "min_height": 170, "is_used": True, "min_year": 2017, "max_year": 2024, "fuel_system": "инжектор", "description": "Хулиганский нейкед."},
    {"id": "m8", "type": "moto", "name": "Honda CB500F", "min_budget": 550000, "max_budget": 900000, "cc": 471, "moto_type": "нейкед", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "трасса", "новичок"], "min_height": 165, "is_used": True, "min_year": 2015, "max_year": 2023, "fuel_system": "инжектор", "description": "Надежный японский нейкед."},
    {"id": "m9", "type": "moto", "name": "Yamaha MT-07", "min_budget": 700000, "max_budget": 1200000, "cc": 689, "moto_type": "нейкед", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "трасса", "новичок"], "min_height": 165, "is_used": True, "min_year": 2014, "max_year": 2024, "fuel_system": "инжектор", "description": "Легендарный мастер торк."},
    {"id": "m10", "type": "moto", "name": "Kawasaki Versys 650", "min_budget": 500000, "max_budget": 900000, "cc": 649, "moto_type": "эндуро/турист", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "трасса", "круиз"], "min_height": 170, "is_used": True, "min_year": 2015, "max_year": 2024, "fuel_system": "инжектор", "description": "Отличный турист."},
    {"id": "m11", "type": "moto", "name": "Royal Enfield Himalayan", "min_budget": 350000, "max_budget": 600000, "cc": 411, "moto_type": "эндуро/турист", "transmission": "механика", "cooling": "воздушное", "purpose": ["трасса", "круиз", "новичок"], "min_height": 165, "is_used": True, "min_year": 2016, "max_year": 2023, "fuel_system": "инжектор", "description": "Индийский вездеход."},
    {"id": "m12", "type": "moto", "name": "Honda NC750X", "min_budget": 800000, "max_budget": 1300000, "cc": 745, "moto_type": "эндуро/турист", "transmission": "автомат", "cooling": "жидкостное", "purpose": ["город", "трасса", "круиз"], "min_height": 170, "is_used": True, "min_year": 2014, "max_year": 2024, "fuel_system": "инжектор", "description": "Универсал с автоматом."},
    {"id": "m13", "type": "moto", "name": "BMW G310R", "min_budget": 400000, "max_budget": 700000, "cc": 313, "moto_type": "нейкед", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "новичок"], "min_height": 160, "is_used": False, "min_year": 2017, "max_year": 2024, "fuel_system": "инжектор", "description": "Бюджетный BMW."},
    {"id": "m14", "type": "moto", "name": "Yamaha YBR 125", "min_budget": 150000, "max_budget": 250000, "cc": 125, "moto_type": "нейкед", "transmission": "механика", "cooling": "воздушное", "purpose": ["город", "новичок"], "min_height": 160, "is_used": True, "min_year": 2005, "max_year": 2019, "fuel_system": "карбюратор", "description": "Рабочая лошадка для города."},
    {"id": "m15", "type": "moto", "name": "Honda CB600F Hornet", "min_budget": 300000, "max_budget": 500000, "cc": 599, "moto_type": "нейкед", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "трасса", "спорт"], "min_height": 165, "is_used": True, "min_year": 2000, "max_year": 2013, "fuel_system": "карбюратор", "description": "Старый, но злой японец."},
    {"id": "m16", "type": "moto", "name": "Harley-Davidson Iron 883", "min_budget": 800000, "max_budget": 1500000, "cc": 883, "moto_type": "чоппер", "transmission": "механика", "cooling": "воздушное", "purpose": ["город", "круиз"], "min_height": 165, "is_used": True, "min_year": 2009, "max_year": 2022, "fuel_system": "инжектор", "description": "Настоящий американский чоппер."},
    
    # ================= АВТОМОБИЛИ =================
    {"id": "a1", "type": "auto", "name": "Lada Granta", "min_budget": 500000, "max_budget": 1000000, "moto_type": "седан", "transmission": "механика", "cooling": "жидкостное", "is_used": False, "min_year": 2011, "max_year": 2024, "fuel_system": "инжектор", "description": "Самый доступный новый седан."},
    {"id": "a2", "type": "auto", "name": "Kia Rio", "min_budget": 800000, "max_budget": 1800000, "moto_type": "седан", "transmission": "автомат", "cooling": "жидкостное", "is_used": True, "min_year": 2011, "max_year": 2023, "fuel_system": "инжектор", "description": "Народный городской автомобиль."},
    {"id": "a3", "type": "auto", "name": "Hyundai Solaris", "min_budget": 700000, "max_budget": 1600000, "moto_type": "седан", "transmission": "механика", "cooling": "жидкостное", "is_used": True, "min_year": 2010, "max_year": 2023, "fuel_system": "инжектор", "description": "Надежный и ликвидный."},
    {"id": "a4", "type": "auto", "name": "Toyota Camry", "min_budget": 1500000, "max_budget": 3500000, "moto_type": "седан", "transmission": "автомат", "cooling": "жидкостное", "is_used": True, "min_year": 2011, "max_year": 2024, "fuel_system": "инжектор", "description": "Бизнес-класс, проверенный временем."},
    {"id": "a5", "type": "auto", "name": "Volkswagen Polo", "min_budget": 600000, "max_budget": 1400000, "moto_type": "хэтчбек", "transmission": "автомат", "cooling": "жидкостное", "is_used": True, "min_year": 2010, "max_year": 2023, "fuel_system": "инжектор", "description": "Немецкое качество в компактном кузове."},
    {"id": "a6", "type": "auto", "name": "Lada Vesta", "min_budget": 600000, "max_budget": 1500000, "moto_type": "седан", "transmission": "механика", "cooling": "жидкостное", "is_used": False, "min_year": 2015, "max_year": 2024, "fuel_system": "инжектор", "description": "Российский седан с современным дизайном."},
    {"id": "a7", "type": "auto", "name": "Kia Sportage", "min_budget": 1500000, "max_budget": 3000000, "moto_type": "кроссовер", "transmission": "автомат", "cooling": "жидкостное", "is_used": True, "min_year": 2010, "max_year": 2024, "fuel_system": "инжектор", "description": "Популярный кроссовер."},
    {"id": "a8", "type": "auto", "name": "Toyota RAV4", "min_budget": 1800000, "max_budget": 3800000, "moto_type": "кроссовер", "transmission": "автомат", "cooling": "жидкостное", "is_used": True, "min_year": 2013, "max_year": 2024, "fuel_system": "инжектор", "description": "Легендарный японский кроссовер."},
    {"id": "a9", "type": "auto", "name": "Lada Niva Legend", "min_budget": 500000, "max_budget": 900000, "moto_type": "внедорожник", "transmission": "механика", "cooling": "жидкостное", "is_used": False, "min_year": 1977, "max_year": 2024, "fuel_system": "инжектор", "description": "Настоящий внедорожник за копейки."},
    {"id": "a10", "type": "auto", "name": "BMW 5 Series", "min_budget": 2000000, "max_budget": 4500000, "moto_type": "седан", "transmission": "автомат", "cooling": "жидкостное", "is_used": True, "min_year": 2010, "max_year": 2024, "fuel_system": "инжектор", "description": "Немецкий премиум-класс."},
]

FAVORITES = {}

class SearchState(StatesGroup):
    vehicle_type = State()
    condition = State()
    budget = State()
    year = State()
    fuel_system = State()
    height = State() 
    cooling = State() 
    purpose = State() 
    body_type = State() 
    transmission = State()

# --- Клавиатуры ---
def kb_main():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="🔍 Подобрать")],
        [KeyboardButton(text="⭐ Моё избранное"), KeyboardButton(text="ℹ️ Помощь")],
    ], resize_keyboard=True)

def kb_cancel():
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="❌ Отмена")]], resize_keyboard=True)

def kb_vehicle_type():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="🏍 Мотоцикл"), KeyboardButton(text="🚗 Автомобиль")],
        [KeyboardButton(text="❌ Отмена")],
    ], resize_keyboard=True)

def kb_condition():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="✨ Новое"), KeyboardButton(text="🔄 Б/У")],
        [KeyboardButton(text="Не важно")],
        [KeyboardButton(text="❌ Отмена")],
    ], resize_keyboard=True)

def kb_fuel():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="Инжектор"), KeyboardButton(text="Карбюратор")],
        [KeyboardButton(text="Не важно")],
        [KeyboardButton(text="❌ Отмена")],
    ], resize_keyboard=True)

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
        [KeyboardButton(text="Скутер")],
        [KeyboardButton(text="Не важно")],
        [KeyboardButton(text="❌ Отмена")],
    ], resize_keyboard=True)

def kb_auto_type():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="Седан"), KeyboardButton(text="Кроссовер")],
        [KeyboardButton(text="Хэтчбек"), KeyboardButton(text="Внедорожник")],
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
        "👋 Привет! Я помогу подобрать транспорт.\n\n"
        "Нажми «🔍 Подобрать», чтобы начать.",
        reply_markup=kb_main()
    )

@dp.message(Command("help"))
@dp.message(F.text == "ℹ️ Помощь")
async def cmd_help(message: Message):
    await message.answer(
        "🤖 <b>Как я работаю:</b>\n\n"
        "1. Выбираешь транспорт (Мото/Авто).\n"
        "2. Указываешь состояние (Новое/БУ).\n"
        "3. Вводишь бюджет, год выпуска и топливо.\n"
        "4. Отвечаешь на вопросы о характеристиках.\n\n"
        "Я нахожу подходящие варианты и даю ссылки на Auto.ru.\n"
        "Можешь сохранять понравившиеся варианты в избранное ⭐.\n\n"
        "Команды:\n/start - перезапуск\n/cancel - отмена",
        parse_mode="HTML"
    )

@dp.message(Command("cancel"))
@dp.message(F.text == "❌ Отмена")
async def cmd_cancel(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("❌ Отменено.", reply_markup=kb_main())

@dp.message(F.text == "⭐ Моё избранное")
async def show_favorites(message: Message):
    user_id = message.from_user.id
    if user_id not in FAVORITES or not FAVORITES[user_id]:
        await message.answer("У тебя пока нет избранного. Жми ⭐ под вариантом.")
        return
    
    txt = "⭐ <b>Твоё избранное:</b>\n\n"
    for i, item_id in enumerate(FAVORITES[user_id], 1):
        item = next((m for m in DATABASE if m["id"] == item_id), None)
        if item:
            txt += f"{i}. <b>{item['name']}</b>\n"
    await message.answer(txt, parse_mode="HTML", reply_markup=kb_main())

@dp.callback_query(F.data.startswith("fav_"))
async def add_to_fav(callback: CallbackQuery):
    item_id = callback.data.split("_")[1]
    user_id = callback.from_user.id
    if user_id not in FAVORITES: FAVORITES[user_id] = []
    if item_id in FAVORITES[user_id]:
        FAVORITES[user_id].remove(item_id)
        await callback.answer("Удалено ❌", show_alert=True)
    else:
        FAVORITES[user_id].append(item_id)
        await callback.answer("Добавлено ⭐", show_alert=True)

# --- ПОДБОР ---
@dp.message(F.text == "🔍 Подобрать")
async def start_search(message: Message, state: FSMContext):
    await state.set_state(SearchState.vehicle_type)
    await message.answer("🤔 Что будем искать?", reply_markup=kb_vehicle_type())

@dp.message(SearchState.vehicle_type)
async def process_vehicle_type(message: Message, state: FSMContext):
    t = message.text.lower()
    if "мото" in t: await state.update_data(v_type="moto")
    elif "авто" in t: await state.update_data(v_type="auto")
    else: return await message.answer("⚠️ Нажми на кнопку.", reply_markup=kb_vehicle_type())
        
    await state.set_state(SearchState.condition)
    await message.answer("✨ <b>Ищем новое или с пробегом?</b>", parse_mode="HTML", reply_markup=kb_condition())

@dp.message(SearchState.condition)
async def process_condition(message: Message, state: FSMContext):
    t = message.text.lower()
    if "новое" in t or "новый" in t: await state.update_data(is_used=False)
    elif "бу" in t or "б/у" in t or "с пробегом" in t: await state.update_data(is_used=True)
    elif "не важно" in t: await state.update_data(is_used="any")
    else: return await message.answer("⚠️ Выбери вариант с клавиатуры.", reply_markup=kb_condition())
        
    await state.set_state(SearchState.budget)
    await message.answer("💰 <b>Введи бюджет в рублях:</b>\nНапример: 200000", parse_mode="HTML", reply_markup=kb_cancel())

@dp.message(SearchState.budget)
async def process_budget(message: Message, state: FSMContext):
    t = message.text.replace(" ", "").replace("₽", "").replace("р", "")
    if not t.isdigit(): return await message.answer("⚠️ Введи число.", reply_markup=kb_cancel())
    b = int(t)
    if b < 100000 or b > 15000000: return await message.answer("⚠️ Бюджет от 100 000 до 15 000 000 ₽", reply_markup=kb_cancel())
    await state.update_data(budget=b)
    
    await state.set_state(SearchState.year)
    await message.answer("📅 <b>Введи год выпуска (от или диапазон):</b>\nНапример: <code>2015</code> или <code>2015-2020</code>", parse_mode="HTML", reply_markup=kb_cancel())

@dp.message(SearchState.year)
async def process_year(message: Message, state: FSMContext):
    t = message.text.strip()
    if "-" in t:
        parts = t.split("-")
        if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            y_min, y_max = int(parts[0]), int(parts[1])
        else:
            return await message.answer("⚠️ Неверный формат. Напиши например: 2015-2020", reply_markup=kb_cancel())
    elif t.isdigit():
        y_min = int(t)
        y_max = 2025
    else:
        return await message.answer("⚠️ Напиши год числом или диапазон (2015-2020).", reply_markup=kb_cancel())
        
    await state.update_data(year_min=y_min, year_max=y_max)
    await state.set_state(SearchState.fuel_system)
    await message.answer("⛽ <b>Выбери тип топливной системы:</b>", parse_mode="HTML", reply_markup=kb_fuel())

@dp.message(SearchState.fuel_system)
async def process_fuel(message: Message, state: FSMContext):
    t = message.text.lower()
    if t == "неважно": t = "не важно"
    if t not in ["инжектор", "карбюратор", "не важно"]:
        return await message.answer("⚠️ Выбери с клавиатуры.", reply_markup=kb_fuel())
    await state.update_data(fuel=t)
    
    d = await state.get_data()
    if d["v_type"] == "moto":
        await state.set_state(SearchState.height)
        await message.answer("📏 <b>Введи рост в см:</b>\nНапример: 175", parse_mode="HTML", reply_markup=kb_cancel())
    else:
        await state.set_state(SearchState.body_type)
        await message.answer("🚗 <b>Выбери тип кузова:</b>", parse_mode="HTML", reply_markup=kb_auto_type())

@dp.message(SearchState.height)
async def process_height(message: Message, state: FSMContext):
    t = message.text.replace("см", "").replace("cm", "").strip()
    if not t.isdigit(): return await message.answer("⚠️ Введи число.", reply_markup=kb_cancel())
    h = int(t)
    if h < 140 or h > 220: return await message.answer("⚠️ Рост от 140 до 220 см", reply_markup=kb_cancel())
    await state.update_data(height=h)
    await state.set_state(SearchState.cooling)
    await message.answer("❄️ <b>Выбери охлаждение:</b>", parse_mode="HTML", reply_markup=kb_cooling())

@dp.message(SearchState.cooling)
async def process_cooling(message: Message, state: FSMContext):
    t = message.text.lower().replace("ё", "е")
    if t not in ["жидкостное", "воздушное", "не важно", "неважно"]: return await message.answer("⚠️ Выбери с клавиатуры.", reply_markup=kb_cooling())
    if "неважно" in t: t = "не важно"
    await state.update_data(cooling=t)
    await state.set_state(SearchState.purpose)
    await message.answer("🎯 <b>Выбери цель:</b>", parse_mode="HTML", reply_markup=kb_purpose())

@dp.message(SearchState.purpose)
async def process_purpose(message: Message, state: FSMContext):
    t = message.text.lower()
    if t not in ["город", "трасса", "спорт", "круиз", "новичок"]: return await message.answer("⚠️ Выбери с клавиатуры.", reply_markup=kb_purpose())
    await state.update_data(purpose=t)
    await state.set_state(SearchState.body_type)
    await message.answer("🏍️ <b>Выбери тип мотоцикла:</b>", parse_mode="HTML", reply_markup=kb_moto_type())

@dp.message(SearchState.body_type)
async def process_body_type(message: Message, state: FSMContext):
    t = message.text.lower().replace("ё", "е")
    if "неважно" in t: t = "не важно"
    d = await state.get_data()
    
    if d["v_type"] == "moto":
        if t not in ["спорт", "нейкед", "чоппер", "эндуро/турист", "скутер", "не важно"]: return await message.answer("⚠️ Выбери с клавиатуры.", reply_markup=kb_moto_type())
    else:
        if t not in ["седан", "кроссовер", "хэтчбек", "внедорожник", "не важно"]: return await message.answer("⚠️ Выбери с клавиатуры.", reply_markup=kb_auto_type())
            
    await state.update_data(body_type=t)
    await state.set_state(SearchState.transmission)
    await message.answer("⚙️ <b>Выбери тип коробки передач:</b>", parse_mode="HTML", reply_markup=kb_transmission())

@dp.message(SearchState.transmission)
async def process_transmission(message: Message, state: FSMContext):
    t = message.text.lower().replace("ё", "е")
    if "неважно" in t: t = "не важно"
    if t not in ["механика", "автомат", "не важно"]: return await message.answer("⚠️ Нажми на кнопку.", reply_markup=kb_transmission())
    
    await state.update_data(transmission=t)
    d = await state.get_data()
    
    res = []
    for m in DATABASE:
        if m["type"] != d["v_type"]: continue
        if m["min_budget"] > d["budget"]: continue
        if d["body_type"] != "не важно" and m["moto_type"] != d["body_type"]: continue
        if d["transmission"] != "не важно" and m["transmission"] != d["transmission"]: continue
        if d["is_used"] != "any" and m["is_used"] != d["is_used"]: continue
        if d["fuel"] != "не важно" and m["fuel_system"] != d["fuel"]: continue
        
        if not (m["max_year"] >= d["year_min"] and m["min_year"] <= d["year_max"]): continue
        
        if d["v_type"] == "moto":
            if m["min_height"] > d.get("height", 0): continue
            if d["cooling"] != "не важно" and m["cooling"] != d["cooling"]: continue
            if d["purpose"] not in m["purpose"]: continue
            
        res.append(m)
        
    res.sort(key=lambda x: x["max_budget"])
    
    if not res:
        await message.answer("😔 Ничего не найдено. Попробуй изменить критерии.", reply_markup=kb_main())
    else:
        await message.answer(f"🔎 <b>Найдено: {len(res)}</b>", parse_mode="HTML")
        
        for i, m in enumerate(res, 1):
            status = "used" if m["is_used"] else "new"
            if d["v_type"] == "moto":
                link = f"https://auto.ru/motorcycle/{status}/?query={m['name'].replace(' ', '%20')}"
            else:
                link = f"https://auto.ru/cars/{status}/?query={m['name'].replace(' ', '%20')}"
                
            used_text = "🔄 Б/У" if m["is_used"] else "✨ Новое"
            year_text = f"{m['min_year']}-{m['max_year']}"
            fuel_text = m['fuel_system'].capitalize()
            
            txt = f"<b>{i}. {m['name']}</b> ({used_text})\n"
            txt += f"📅 Года: {year_text} | ⛽ {fuel_text}\n"
            txt += f"💬 {m['description']}\n"
            
            kb = InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="🔍 Найти на Auto.ru", url=link)],
                [InlineKeyboardButton(text="⭐ В избранное", callback_data=f"fav_{m['id']}")]
            ])
            await message.answer(txt, parse_mode="HTML", reply_markup=kb)
            
        await message.answer("Хочешь ещё? Нажми «🔍 Подобрать»", reply_markup=kb_main())
    await state.clear()

async def main():
    print("🚀 Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())