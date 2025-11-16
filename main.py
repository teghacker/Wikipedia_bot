from database import *
from aiogram import F
import wikipedia
import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters.command import Command
from config import *
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode 

logging.basicConfig(level=logging.INFO)


bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

@dp.message(Command('start'))
async def Wiki(message: types.Message):

    await message.reply(f'Salom! {message.from_user.full_name} men sizga Wikipedia dan malumot topib beraman.')

@dp.message(Command('qidiruv'))
async def base(message: types.Message):
    await bot.send_chat_action(chat_id=message.from_user.id ,action='typing')
    
    user_id = message.from_user.id
    searches = get_searches(user_id)
    if searches:
        search_text = '\n'.join([search[0] for search in searches])
        await message.reply(f'Siz qidirgan malumotlar: \n{search_text}\n')
    else:
        await message.reply('Siz hali hech narsa qidirmadingiz')
@dp.message(F.text)
async def Search(message: types.Message):
    try:
        ID = message.from_user.id
        USERNAME = message.from_user.username
        FULL_NAME = message.from_user.full_name
        SEARCHES = message.text
        save_user_data(user_id=ID, username=USERNAME, full_name=FULL_NAME, searches=SEARCHES)
        await bot.send_chat_action(chat_id=message.from_user.id ,action='typing')
        xabar = message.text
        wikipedia.set_lang('uz')
        await message.reply(f"<b>{wikipedia.summary(xabar)}</b>", parse_mode="HTML")
    except:
        await message.reply('Ma\'lumot topilmadi!')
async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Exit')
