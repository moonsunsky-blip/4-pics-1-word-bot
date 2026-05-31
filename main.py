import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.utils.media_group import MediaGroupBuilder
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path = tok.env)

TOKEN = os.getenv("BOT_TOKEN")
correct_answer = "зима"

bot = Bot(token=TOKEN)
dp = Dispatcher()

game_started = False

def get_main_menu():
    builder = InlineKeyboardBuilder()
    builder.row(types.InlineKeyboardButton(text="🎮 начать игру", callback_data="start_game"))
    builder.row(types.InlineKeyboardButton(text="📜 Правила", callback_data="rules"))
    return builder.as_markup()


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "ЭТО ИГРА << 4 картинки 1 слово >> готов начать?", 
        reply_markup=get_main_menu()
    )


    # скоро добавим отправку картинки

@dp.callback_query(lambda c: c.data == "start_game") 
async def process_start_game(callback_query: types.CallbackQuery):
    global game_started
    game_started = True
    await callback_query.answer()

    album = MediaGroupBuilder(caption = "уровень 1 ")    

    album.add_photo(media = "https://img.freepik.com/free-photo/forest-surrounded-by-trees-covered-snow-sunlight-larvik-norway_181624-16468.jpg")
    album.add_photo(media = "https://tse2.mm.bing.net/th/id/OIP.DaZKcOO2jmqG3m5Txg-zRwHaE7?rs=1&pid=ImgDetMain&o=7&rm=3")
    album.add_photo(media = "https://bipbap.ru/wp-content/uploads/2017/09/rabstol_net_winter_40-1.jpg")
    album.add_photo(media = "https://tse1.mm.bing.net/th/id/OIP.mRArlWCwevYZB59Jh6rGuQHaE4?rs=1&pid=ImgDetMain&o=7&rm=3")

    await callback_query.message.answer_media_group(media = album.build())

    await callback_query.message.answer("Игра начинается! Уровень 1. Жду твое слово:")

@dp.callback_query(lambda c: c.data == "rules")
async def process_rules(callback_query: types.CallbackQuery):
    await callback_query.answer()
    await callback_query.message.answer("Правила просты, надо просто угадать слово по 4 картинкам ")


@dp.message()
async def check_word(message: types.Message):
    global game_started
    if not game_started:
        return
    user_name = message.from_user.first_name
    user_answer = message.text.lower()
 

    print(f"ID: {message.from_user.id} | {user_name}: {message.text}")




    if user_answer == correct_answer:
        
        await message.answer(f"Правильно! {user_name}, ты угадал! 🎉")
        await message.answer("Вернуться в меню?", reply_markup=get_main_menu())
        game_started = False 
    else:
        await message.answer(f"Подумай еще, {user_name} 🤔")


async def main():
    print("Бот вошел в сеть и ждет сообщений...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
