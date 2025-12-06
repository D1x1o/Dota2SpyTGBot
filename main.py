import telebot
from telebot import types
import webbrowser
import gethero 
import random

print("БОТ ЗАПУЩЕН, ВЫПОЛНЕНИЕ........")

def getSpyPlayer(maxPlayers):
    return random.randint(1,maxPlayers)

bot = telebot.TeleBot('')

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, f'Привет, {message.from_user.first_name}!')
    bot.send_message(message.chat.id, f'Для начала игры напишите /startnewgame \nМой ГитХаб /git \nДля помощи /help')

    
@bot.message_handler(commands=['help'])
def start(message):
    bot.send_message(message.chat.id, f'Для начала игры напишите /startnewgame \nМой ГитХаб /git \nДля помощи /help')

@bot.message_handler(commands=['git', 'github', 'GitHub', 'GITHUB'])
def start(message):
    webbrowser.open('https://github.com/D1x1o')




@bot.message_handler(commands=['startnewgame'])
def start_game(message):
    chat_id = message.chat.id
    if chat_id in hero_dict:
        del hero_dict[chat_id]
    markup = types.InlineKeyboardMarkup()
    btn2 = types.InlineKeyboardButton("2", callback_data='2')
    btn3 = types.InlineKeyboardButton("3", callback_data='3')
    btn4 = types.InlineKeyboardButton("4", callback_data='4')
    btn5 = types.InlineKeyboardButton("5", callback_data='5')
    btn6 = types.InlineKeyboardButton("6", callback_data='6')
    markup.row(btn2, btn3)
    markup.row(btn4, btn5, btn6)
    bot.send_message(message.chat.id, 'Выберите количество игроков', reply_markup=markup )


current_players = {}
spy_players = {}
hero_dict = {}
@bot.callback_query_handler(func=lambda callback: True)
def callback_message(callback):
    global hero_dict, current_players, spy_players    
    chat_id = callback.message.chat.id
    if chat_id not in hero_dict:
        hero_dict[chat_id] = gethero.generateHeroStr()
    if callback.data.isdigit():
        total_players = int(callback.data)
        bot.delete_message(chat_id, callback.message.message_id)
        bot.send_message(chat_id, f"Выбрано {total_players} игроков")

        current_players[chat_id] = 1
        current_players[f"{chat_id}_total"] = total_players
        spy_players[chat_id] = getSpyPlayer(total_players)

        send_player_intro(chat_id)

    elif callback.data.startswith("show_"):
        player_num = int(callback.data.split("_")[1])
        bot.delete_message(chat_id, callback.message.message_id)

        if player_num == spy_players[chat_id]:
            text = f"Игрок №{player_num}:       ВЫ ШПИОН 🤫!"
        else:
            text = f"Игрок №{player_num}:       Герой - {hero_dict[chat_id]} 🙂"

        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("Далее", callback_data="next_player"))
        bot.send_message(chat_id, text, reply_markup=markup)

    elif callback.data == "next_player":
        bot.delete_message(chat_id, callback.message.message_id)
        current_players[chat_id] += 1
        send_player_intro(chat_id)


def send_player_intro(chat_id):
    player_num = current_players[chat_id]
    total = current_players[f"{chat_id}_total"]

    if player_num > total:
        bot.send_message(chat_id, "Все игроки посмотрели свои роли.")
        bot.send_message(chat_id, "Начать новую игру: /startnewgame")
        return

    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("Показать", callback_data=f"show_{player_num}"))
    bot.send_message(chat_id, f"Игрок №{player_num}", reply_markup=markup)


@bot.message_handler()
def info(message):
    if message.text.lower() == "айди":
        bot.reply_to(message, f'ID: {message.from_user.id}')
    elif message.text.lower() == "привет":
        bot.send_message(message.chat.id, f'Привет, {message.from_user.first_name}!')
    else:
        bot.send_message(message.chat.id, f'Неизвестная команда, исользуйте /help!')

bot.polling(non_stop=True)

