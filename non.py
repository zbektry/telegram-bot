from telegram import Update
from telegram.ext import *
import random
import requests

token = 
api_key = 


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
