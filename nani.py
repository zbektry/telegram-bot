from telegram import Update
from telegram.ext import *
import random
import requests
token = "9284088863:AAEmoRDeMnbGrqI8KXqU2ebBJ-7ZL94a88A"
apikey = "37d35c50"

async def films(update: Update, context: ContextTypes.DEFAULT_TYPE):
    title = "  ".join(context.args)
    url = f"http://www.omdbapi.com/?apikey={apikey}&t={title}"
    response = requests.get(url).json()
    name_title = response["Title"]
    Year = response["Year"]
    released = response["Released"]
    runtime = response["Runtime"]
    genre = response["Genre"]
    poster = response["Poster"]
    await update.message.reply_text(f"Название фильма: {name_title} \n "
                                    f"Год выпуска: {Year} \n "
                                    f"Реализован: {released} \n "
                                    f"Время фильма: {runtime} \n "
                                    f"Жанр: {genre} \n ")
    await update.message.reply_photo(poster)


app = ApplicationBuilder().token(token).build()
app.add_handler(CommandHandler("films", films))
app.run_polling()