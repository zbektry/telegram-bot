from urllib import response

import requests
from telegram import Update
from telegram.ext import *
import random
import requests
token = "9284088863:AAEmoRDeMnbGrqI8KXqU2ebBJ-7ZL94a88A"
apikey = "007283e569034f658e1141945262611"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет, я бот")

# async def help(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     await update.message.reply_audio('C:/Users/user/Desktop/питон/cicada_night_forest.mp3')

async def image (update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_photo('https://espanarusa.com/files/autoupload/83/53/72/jpsr30hf466456.jpg')

# async def randoms(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     a = random.randint(1, 5)
#     text = int(update.message.text)
#     if text == a:
#           await update.message.reply_text(f"Ты угадал {a}")
#     else:
#         await update.message.reply_text(f"Ты не угадал {a}")
    
async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    city = update.message.text
    url = f"https://api.weatherapi.com/v1/current.json?key={apikey}&q={city}"
    response = requests.get(url).json()

    country = response["location"]["country"]
    temperature = response["current"]["temp_c"]
    feels_like = response["current"]["feelslike_c"]
    condition = response["current"]["condition"]["text"]
    wind_kph = response["current"]["wind_kph"]



    await update.message.reply_text(f"Указаный город: {city} \n Страна: {country} \n Температура: {temperature} \n Ощущается как: {feels_like} \n Погода: {condition} \n Скорость ветра: {wind_kph} \n ")

app = ApplicationBuilder().token(token).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, weather))
# app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, help))
app.add_handler(CommandHandler("image", image))
# app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, randoms))
app.run_polling()