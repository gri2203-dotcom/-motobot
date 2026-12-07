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
    # МОТОЦИКЛЫ
    {"id": "mt07", "type": "moto", "name": "Yamaha MT-07", "min_budget": 700000, "max_budget": 1200000, "cc": 689, "moto_type": "нейкед", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "трасса", "новичок"], "min_height": 165, "description": "Легендарный 'мастер торк'. Очень резвый и легкий."},
    {"id": "ninja400", "type": "moto", "name": "Kawasaki Ninja 400", "min_budget": 450000, "max_budget": 750000, "cc": 399, "moto_type": "спорт", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "новичок", "спорт"], "min_height": 160, "description": "Лучший спорт-байк для новичков. Удобная посадка."},
    {"id": "cb500f", "type": "moto", "name": "Honda CB500F", "min_budget": 550000, "max_budget": 900000, "cc": 471, "moto_type": "нейкед", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "трасса", "новичок"], "min_height": 165, "description": "Сама надежность. Золотая середина."},
    {"id": "g310r", "type": "moto", "name": "BMW G310R", "min_budget": 400000, "max_budget": 700000, "cc": 313, "moto_type": "нейкед", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "новичок"], "min_height": 160, "description": "Бюджетный вход в мир BMW."},
    {"id": "duke390", "type": "moto", "name": "KTM Duke 390", "min_budget": 500000, "max_budget": 850000, "cc": 373, "moto_type": "нейкед", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "спорт"], "min_height": 170, "description": "Хулиган! Очень злой и легкий."},
    
    # АВТОМОБИЛИ
    {"id": "camry", "type": "auto", "name": "Toyota Camry", "min_budget": 1500000, "max_budget": 3500000, "moto_type": "седан", "transmission": "автомат", "cooling": "жидкостное", "description": "Народный выбор для бизнеса и комфортных поездок. Надежная и ликвидная."},
    {"id": "rio", "type": "auto", "name": "Kia Rio", "min_budget": 800000, "max_budget": 1800000, "moto_type": "седан", "transmission": "автомат", "cooling": "жидкостное", "description": "Идеальный городской автомобиль. Экономичный и простой в обслуживании."},
    {"id": "tiguan", "type": "auto", "name": "Volkswagen Tiguan", "min_budget": 2000000, "max_budget": 4500000, "moto_type": "кроссовер", "transmission": "автомат", "cooling": "жидкостное", "description": "Сбалансированный кроссовер. Хорошая шумоизоляция и управляемость."},
    {"id": "niva", "type": "auto", "name": "Lada Niva Legend", "min_budget": 500000, "max_budget": 900000, "moto_type": "внедорожник", "transmission": "механика", "cooling": "жидкостное", "description": "Легендарный внедорожник. Проходимость есть, комфорта нет, но в грязи не подведет."},
    {"id": "k5", "type": "auto", "name": "Kia K5", "min_budget": 1800000, "max_budget": 3200000, "moto_type": "седан", "transmission": "автомат", "cooling": "жидкостное", "description": "Стильный и современный седан. Много технологий за свои деньги."}
]

FAVORITES = {}

class SearchState(StatesGroup):
    vehicle_type = State()
    budget = State()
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
        "Сначала выбираешь транспорт (Мото или Авто). Потом я задаю нужные вопросы.\n\n"
        "Можешь сохранять варианты в избранное ⭐.\n\n"
        "Команды:\n/start /help /cancel",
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
        await message.answer("У тебя пока нет избранного. Жми ⭐ под вариантом, чтобы добавить.")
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
    
    if user_id not in FAVORITES:
        FAVORITES[user_id] = []
        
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

# Защита: если пишут текст вместо выбора
@dp.message(SearchState.vehicle_type)
async def process_vehicle_type(message: Message, state: FSMContext):
    t = message.text.lower()
    if "мото" in t:
        await state.update_data(v_type="moto")
    elif "авто" in t:
        await state.update_data(v_type="auto")
    else:
        return await message.answer("⚠️ Пожалуйста, нажми на кнопку ниже (Мотоцикл или Автомобиль).", reply_markup=kb_vehicle_type())
        
    await state.set_state(SearchState.budget)
    await message.answer("💰 <b>Введи бюджет в рублях:</b>\nНапример: 1000000", parse_mode="HTML", reply_markup=kb_cancel())

@dp.message(SearchState.budget)
async def process_budget(message: Message, state: FSMContext):
    t = message.text.replace(" ", "").replace("₽", "").replace("р", "")
    if not t.isdigit():
        return await message.answer("⚠️ Введи именно число (например 800000).", reply_markup=kb_cancel())
    b = int(t)
    if b < 50000 or b > 20000000:
        return await message.answer("⚠️ Бюджет от 50 000 до 20 000 000 ₽", reply_markup=kb_cancel())
    await state.update_data(budget=b)
    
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
    if not t.isdigit():
        return await message.answer("⚠️ Введи рост числом.", reply_markup=kb_cancel())
    h = int(t)
    if h < 140 or h > 220:
        return await message.answer("⚠️ Рост от 140 до 220 см", reply_markup=kb_cancel())
    await state.update_data(height=h)
    await state.set_state(SearchState.cooling)
    await message.answer("❄️ <b>Выбери охлаждение:</b>", parse_mode="HTML", reply_markup=kb_cooling())

@dp.message(SearchState.cooling)
async def process_cooling(message: Message, state: FSMContext):
    t = message.text.lower()
    if t not in ["жидкостное", "воздушное", "не важно", "неважно"]:
        return await message.answer("⚠️ Выбери вариант с клавиатуры.", reply_markup=kb_cooling())
    if t == "неважно": t = "не важно"
    await state.update_data(cooling=t)
    await state.set_state(SearchState.purpose)
    await message.answer("🎯 <b>Выбери цель:</b>", parse_mode="HTML", reply_markup=kb_purpose())

@dp.message(SearchState.purpose)
async def process_purpose(message: Message, state: FSMContext):
    t = message.text.lower()
    if t not in ["город", "трасса", "спорт", "круиз", "новичок"]:
        return await message.answer("⚠️ Выбери цель с клавиатуры.", reply_markup=kb_purpose())
    await state.update_data(purpose=t)
    await state.set_state(SearchState.body_type)
    await message.answer("🏍️ <b>Выбери тип мотоцикла:</b>", parse_mode="HTML", reply_markup=kb_moto_type())

@dp.message(SearchState.body_type)
async def process_body_type(message: Message, state: FSMContext):
    t = message.text.lower()
    if t == "неважно": t = "не важно"
    d = await state.get_data()
    
    if d["v_type"] == "moto":
        if t not in ["спорт", "нейкед", "чоппер", "эндуро/турист", "не важно"]:
            return await message.answer("⚠️ Выбери тип мотоцикла с клавиатуры.", reply_markup=kb_moto_type())
    else:
        if t not in ["седан", "кроссовер", "хэтчбек", "внедорожник", "не важно"]:
            return await message.answer("⚠️ Выбери тип кузова с клавиатуры.", reply_markup=kb_auto_type())
            
    await state.update_data(body_type=t)
    await state.set_state(SearchState.transmission)
    await message.answer("⚙️ <b>Выбери тип коробки передач:</b>", parse_mode="HTML", reply_markup=kb_transmission())

@dp.message(SearchState.transmission)
async def process_transmission(message: Message, state: FSMContext):
    t = message.text.lower()
    if t == "неважно": t = "не важно"
    if t not in ["механика", "автомат", "не важно"]:
        return await message.answer("⚠️ Пожалуйста, нажми кнопку (Механика, Автомат, Не важно).", reply_markup=kb_transmission())
    
    await state.update_data(transmission=t)
    d = await state.get_data()
    
    res = []
    for m in DATABASE:
        if m["type"] != d["v_type"]: continue
        if m["min_budget"] > d["budget"]: continue
        if d["body_type"] != "не важно" and m["moto_type"] != d["body_type"]: continue
        if d["transmission"] != "не важно" and m["transmission"] != d["transmission"]: continue
        
        if d["v_type"] == "moto":
            if m["min_height"] > d.get("height", 0): continue
            if d["cooling"] != "не важно" and m["cooling"] != d["cooling"]: continue
            if d["purpose"] not in m["purpose"]: continue
            
        res.append(m)
        
    res.sort(key=lambda x: x["max_budget"])
    
    if not res:
        await message.answer("😔 Ничего не найдено. Попробуй изменить критерии.", reply_markup=kb_main())
    else:
        tips = [
            "Перед покупкой обязательно проверь историю по VIN.",
            "Не забудь про страховку и ТО — это скрытые расходы.",
            "Торг уместен всегда, даже в салонах.",
            "Проверь комплектацию: иногда допы выгоднее ставить самому."
        ]
        
        txt_start = f"🔎 <b>Найдено: {len(res)}</b>\n\n"
        txt_start += f"💡 <i>Совет: {random.choice(tips)}</i>\n\n"
        await message.answer(txt_start, parse_mode="HTML")
        
        for i, m in enumerate(res, 1):
            if d["v_type"] == "moto":
                link = f"https://auto.ru/motorcycle/all/?query={m['name'].replace(' ', '%20')}"
                info = f"📊 {m.get('cc', '')} см³ | {m.get('cooling', '')} | {m['moto_type']} | {m['transmission']} | до {m['max_budget']} ₽"
            else:
                link = f"https://auto.ru/cars/all/?query={m['name'].replace(' ', '%20')}"
                info = f"🚗 {m['moto_type'].capitalize()} | {m['transmission']} | до {m['max_budget']} ₽"
            
            txt = f"<b>{i}. {m['name']}</b>\n"
            txt += f"{info}\n"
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