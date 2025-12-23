import asyncio
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import CallbackQuery, Message

import keyboards as kb
import config as cfg

logging.basicConfig(level=logging.INFO)

bot = Bot(token=cfg.token1)
dp = Dispatcher()

CHANNEL = "@BonuskaShop"
WELCOME_PHOTO = "AgACAgIAAxkBAAMEaUfgZHhXn0Ebi4eTEFS4k2hfmWUAAssOaxvk10BKA0ve1docPEIBAAMCAANtAAM2BA"
FAQ = """▎<b>❓ FAQ</b>

1. <b>Что такое физические номера для Telegram?</b>
Это виртуальные номера, используемые для регистрации в Telegram.

2. <b>Как получить номер?</b>
Номер можно получить написав продавцу - @anticasue.

3. <b>Сколько стоит номер?</b>
Стоимость зависит от желаемого региона. Узнать прайс можно в самом боте.

4. <b>Могу ли я использовать номер повторно?</b>
Нет, каждый номер выдается один раз.

5. <b>Как долго я могу использовать номер?</b>
Номер активен до тех пор, пока вы его используете в Telegram.

6. <b>Могу ли я получить номер для других мессенджеров?</b>
Нет, номера предоставляются только для Telegram.

7. <b>Как связаться с поддержкой?</b>
Если у вас есть вопросы или предложения напишите нам в личные сообщения - @anticasue.

8. <b>Ваши номера безопасны?</b>
Наши номера защищены гарантией, которая действует 3 дня после покупки номера"""
WELCOME_TEXT = """
👋 Здравствуйте, <b>{name}</b>!
Добро пожаловать в наш бот!

@BonuskaShop_Bot — надёжный бот для покупки физических номеров в Telegram

<blockquote><b>ПОЧЕМУ СТОИТ ВЫБРАТЬ ИМЕННО НАС?</b>

💵 Доступные цены  
💳 Оплата в <b>BYN, ₽, TON, ⭐️</b>  
💰 Гарантия на аккаунты до 3 дней  
✅ Скидки на опт</blockquote>

💬 По всем вопросам — к администратору
"""


async def is_subscribed(user_id: int) -> bool:
    member = await bot.get_chat_member(CHANNEL, user_id)
    return member.status in ("creator", "administrator", "member")


async def require_sub(message: Message | CallbackQuery) -> bool:
    user_id = message.from_user.id
    if not await is_subscribed(user_id):
        await message.answer(
            "<b>Подпишитесь, чтобы продолжить</b>",
            parse_mode="html",
            reply_markup=kb.channel
        )
        return False
    return True


async def send_welcome(message: Message, name: str):
    await message.answer_photo(
        photo=WELCOME_PHOTO,
        caption=WELCOME_TEXT.format(name=name),
        parse_mode="html",
        reply_markup=kb.setting
    )


# ---------- ХЕНДЛЕРЫ ----------

@dp.message(CommandStart())
async def start(message: Message):
    if not await require_sub(message):
        return
    await send_welcome(message, message.from_user.first_name)


@dp.callback_query(F.data == "back")
async def back(callback: CallbackQuery):
    await callback.message.delete()
    await send_welcome(callback.message, callback.from_user.first_name)
    
@dp.callback_query(F.data == "num_back")
async def num_back(callback: CallbackQuery):
    await callback.message.delete()
    await callback.message.answer(
        text = f'{cfg.num}', 
        parse_mode = 'html',
        reply_markup = kb.numberInfo1)


@dp.callback_query(F.data == "check_sub")
async def check_sub(callback: CallbackQuery):
    if not await is_subscribed(callback.from_user.id):
        await callback.message.answer("<b>Вы не подписались!</b>", parse_mode="html")
        return

    await callback.message.edit_text("✅ Вы подписались на канал!")
    await send_welcome(callback.message, callback.from_user.first_name)


@dp.callback_query(F.data == "FAQ")
async def faq(callback: CallbackQuery):
    if not await require_sub(callback):
        return

    await callback.message.delete()
    await callback.message.answer(
        text = FAQ,
        parse_mode="html",
        reply_markup=kb.faq
    )


@dp.message()
async def any_message(message: Message):
    if not await require_sub(message):
        return
    await send_welcome(message, message.from_user.first_name)


@dp.callback_query(F.data == "num")
async def numbers(callback: CallbackQuery):
    if not await require_sub(callback):
        return

    await callback.message.delete()
    await callback.message.answer(
        f"{cfg.num}:",
        parse_mode="html",
        reply_markup=kb.numberInfo1
    )


@dp.callback_query(F.data.startswith("page_"))
async def pages(callback: CallbackQuery):
    if not await require_sub(callback):
        return

    page = int(callback.data.split("_")[1])
    keyboards = {
        1: kb.numberInfo1,
        2: kb.numberInfo2,
        3: kb.numberInfo3,
        4: kb.numberInfo4,
        5: kb.numberInfo5,
    }
    await callback.message.edit_reply_markup(reply_markup=keyboards[page])


@dp.callback_query(F.data.startswith("numInfo"))
async def num_info(callback: CallbackQuery):
    if not await require_sub(callback):
        return
    data = callback.data.split(":")
    text = data[1]
    index = 0
    for i in range(0, len(cfg.countries)):
        if cfg.countries[i][0] == text:
            index = i
            break
    info = cfg.countries[index]
    # key = callback.data.split(":")[1]
    # info = next(c for c in cfg.countries if c[0] == key)

    caption = (
        f"<b>{info[3]} {info[0]} ({info[1]})</b>\n\n"
        f"• Цена: <b>{info[2]}₽</b>\n"
        f"• Отлега: <b>от 3 дней</b>\n"
        f"• Спамблок: <b>Нет ❌</b>\n"
        f"• Пароль на аккаунте: <b>Нет ❌</b>\n"
        f"• Premium: <b>Нет ❌</b>\n"
        f"• Гарантия: <b>до 3 дней</b>"
    )

    await callback.message.delete()
    await callback.message.answer_photo(
        photo=info[4],
        caption=caption,
        parse_mode="html",
        reply_markup=kb.info_back
    )



async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())