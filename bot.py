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
    {"id": "mt07", "type": "moto", "name": "Yamaha MT-07", "min_budget": 700000, "max_budget": 1200000, "cc": 689, "moto_type": "нейкед", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "трасса", "новичок"], "min_height": 165, "is_used": False, "description": "Легендарный 'мастер торк'. Очень резвый и легкий."},
    {"id": "ninja400", "type": "moto", "name": "Kawasaki Ninja 400", "min_budget": 450000, "max_budget": 750000, "cc": 399, "moto_type": "спорт", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "новичок", "спорт"], "min_height": 160, "is_used": True, "description": "Лучший спорт-байк для новичков. Много хороших вариантов на вторичке."},
    {"id": "cb500f", "type": "moto", "name": "Honda CB500F", "min_budget": 550000, "max_budget": 900000, "cc": 471, "moto_type": "нейкед", "transmission": "механика", "cooling": "жидкостное", "purpose": ["город", "трасса", "новичок"], "min_height": 165, "is_used": True, "description": "Сама надежность. Золотая середина."},
    
    # АВТОМОБИЛИ
    {"id": "camry", "type": "auto", "name": "Toyota Camry", "min_budget": 1500000, "max_budget": 3500000, "moto_type": "седан", "transmission": "автомат", "cooling": "жидкостное", "is_used": True, "description": "Народный выбор для бизнеса и комфортных поездок."},
    {"id": "rio", "type": "auto", "name": "Kia Rio", "min_budget": 800000, "max_budget": 1800000, "moto_type": "седан", "transmission": "автомат", "cooling": "жидкостное", "is_used": False, "description": "Идеальный городской автомобиль."},
    {"id": "vesta", "type": "auto", "name": "Lada Vesta", "min_budget": 600000, "max_budget": 1500000, "moto_type": "седан", "transmission": "механика", "cooling": "жидкостное", "is_used": False, "description": "Российский седан. Дешевый в обслуживании, запчасти есть везде."},
    {"id": "solaris", "type": "auto", "name": "Hyundai Solaris", "min_budget": 700000, "max_budget": 1600000, "moto_type": "седан", "transmission": "механика", "cooling": "жидкостное", "is_used": True, "description": "Народный любимец. Надежный движок и доступные запчасти."},
]

FAVORITES = {}

class SearchState(StatesGroup):
    vehicle_type = State()
    condition = State() # Новый или Б/У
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

def kb_condition():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="✨ Новое"), KeyboardButton(text="🔄 Б/У")],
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
    await message.answer("💰 <b>Введи бюджет в рублях:</b>\nНапример: 1000000", parse_mode="HTML", reply_markup=kb_cancel())

@dp.message(SearchState.budget)
async def process_budget(message: Message, state: FSMContext):
    t = message.text.replace(" ", "").replace("₽", "").replace("р", "")
    if not t.isdigit(): return await message.answer("⚠️ Введи число.", reply_markup=kb_cancel())
    b = int(t)
    if b < 50000 or b > 20000000: return await message.answer("⚠️ Бюджет от 50 000 до 20 000 000 ₽", reply_markup=kb_cancel())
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
        if t not in ["спорт", "нейкед", "чоппер", "эндуро/турист", "не важно"]: return await message.answer("⚠️ Выбери с клавиатуры.", reply_markup=kb_moto_type())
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
        if d["is_used"] != "any" and m["is_used"] != d["is_used"]: continue # Фильтр по б/у
        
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
            # Формируем правильную ссылку (новое или б/у)
            status = "used" if m["is_used"] else "new"
            if d["v_type"] == "moto":
                link = f"https://auto.ru/motorcycle/{status}/?query={m['name'].replace(' ', '%20')}"
            else:
                link = f"https://auto.ru/cars/{status}/?query={m['name'].replace(' ', '%20')}"
                
            used_text = "🔄 Б/У" if m["is_used"] else "✨ Новое"
            
            txt = f"<b>{i}. {m['name']}</b> ({used_text})\n"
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