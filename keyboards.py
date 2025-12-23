from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

channelList = 't.me/BonuskaShop'

channel = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text = '➕ Подписаться', url = channelList) ],
    [InlineKeyboardButton(text = '✅ Я подписался', callback_data = 'check_sub')]
])

setting = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='🛒 Физ Номера', callback_data='num')],
    [InlineKeyboardButton(text='📎 Канал с отзывами', url='https://t.me/AnticasueRep'), InlineKeyboardButton(text='👨‍💻 Администратор', url='t.me/anticasue')],
    [InlineKeyboardButton(text='❓ FAQ', callback_data='FAQ')]
])

faq = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='◀️ Назад', callback_data='back')]
])


countries = [
    ("Мьянма", "+95"),
    ("Индия", "+91"),
    ("Канада", "+1"),
    ("США", "+1"),
    ("Египет", "+20"),
    ("Индонезия", "+62"),
    ("Колумбия", "+57"),
    ("Бангладеш", "+880"),
    ("Марокко", "+212"),
    ("Бразилия", "+55"),
    ("Пакистан", "+92"),
    ("Аргентина", "+54"),
    ("Вьетнам", "+84"),
    ("Непал", "+977"),
    ("Филиппины", "+63"),
    ("Мадагаскар", "+261"),
    ("Румыния", "+40"),
    ("Азербайджан", "+994"),
    ("Алжир", "+213"),
    ("Лаос", "+856"),
    ("Куба", "+53"),
    ("Иран", "+98"),
    ("Афганистан", "+93"),
    ("Великобритания", "+44"),
    ("Зимбабве", "+263"),
    ("Камерун", "+237"),
    ("Беларусь", "+375"),
    ("Йемен", "+967"),
    ("Монголия", "+976"),
    ("Китай", "+86"),
    ("Малайзия", "+60"),
    ("Мексика", "+52"),
    ("Болгария", "+359"),
    ("Киргизия", "+996"),
    ("Испания", "+34"),
    ("Португалия", "+351"),
    ("Нигер", "+227"),
    ("Украина", "+380"),
    ("Венесуэла", "+58"),
    ("Греция", "+30"),
    ("Ангола", "+244"),
    ("Польша", "+48"),
    ("Казахстан", "+7"),
    ("Замбия", "+260"),
    ("Ирландия", "+353"),
    ("Латвия", "+371"),
    ("Германия", "+49"),
    ("Ливан", "+961"),
    ("Перу", "+51"),
    ("Фиджи", "+670"),
    ("Дания", "+45"),
    ("Бельгия", "+32"),
    ("Босния и Герцеговина", "+387"),
    ("Новая Зеландия", "+64"),
    ("Венгрия", "+36"),
    ("Гондурас", "+504"),
    ("Италия", "+39"),
    ("Коста-Рика", "+506"),
    ("Никарагуа", "+505"),
    ("ОАЭ", "+971")
]

info_back = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='🏠 Вернуться', callback_data='num_back'), InlineKeyboardButton(text='💬 Написать продавцу', url = 't.me/anticasue')]])

def generate_keyboards(country_list):
    keyboards = []
    chunk_size = 12 

    for page_index in range(0, len(country_list), chunk_size):
        chunk = country_list[page_index:page_index + chunk_size]

        rows = []

        for j in range(0, len(chunk), 3):
            row = [
                InlineKeyboardButton(
                    text=f"{code} {name}",
                    callback_data=f'numInfo:{name}'
                )
                for name, code in chunk[j:j + 3]
            ]
            rows.append(row)

        nav_row = []

        is_first = page_index == 0
        is_last = page_index + chunk_size >= len(country_list)

        if is_first:
            nav_row.append(InlineKeyboardButton(text="🏠 Главное меню", callback_data="back"))
            nav_row.append(InlineKeyboardButton(text="➡️ Далее", callback_data="page_2"))

        elif is_last:
            nav_row.append(InlineKeyboardButton(text="⬅️ Назад", callback_data=f"page_{len(keyboards)}"))

        else:
            prev_page = len(keyboards)
            next_page = len(keyboards) + 2
            k = len(keyboards) + 1
            nav_row.append(InlineKeyboardButton(text="⬅️ Назад", callback_data=f"page_{prev_page}"))
            nav_row.append(InlineKeyboardButton(text=f"➡️ Далее ({k}/5)", callback_data=f"page_{next_page}"))

        rows.append(nav_row)

        keyboards.append(InlineKeyboardMarkup(inline_keyboard=rows))

    return keyboards



all_keyboards = generate_keyboards(countries)
print(len(all_keyboards))
numberInfo1 = all_keyboards[0]
numberInfo2 = all_keyboards[1]
numberInfo3 = all_keyboards[2]
numberInfo4 = all_keyboards[3]
numberInfo5 = all_keyboards[4]