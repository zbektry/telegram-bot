from telegram import Update
from telegram.ext import *
import random
import requests

token = "9284088863:AAEmoRDeMnbGrqI8KXqU2ebBJ-7ZL94a88A"
api_key = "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"


async def ai_bot(update: Update, context: CallbackContext):
    user_text = update.message.text
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "openrouter/free",
        "messages": [
            {"role": "user", "content": user_text}
        ]
    }

    response = requests.post(url, headers=headers, json=data)
    result = response.json()
    print(result)
    print(response.status_code)
    answer = result["choices"][0]["message"]["content"]
    await update.message.reply_text(answer)



app = ApplicationBuilder().token(token).build()
app.add_handler(CommandHandler("ai",ai_bot))
app.run_polling()