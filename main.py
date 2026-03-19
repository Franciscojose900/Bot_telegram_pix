import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8621048158:AAErt1I2iIu9K8M1v2uoK3E0-xa1pKrkCvE"
MP_TOKEN = "APP_USR-6876416856653688-031908-924b03032a9abc84c40c69b8c0482c20-3273967327"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔥 Bem-vindo!\nUse /recarga 20 para gerar um Pix.")

async def recarga(update: Update, context: ContextTypes.DEFAULT_TYPE):
    valor = int(context.args[0])

    payment_data = {
        "transaction_amount": valor,
        "payment_method_id": "pix",
        "payer": {
            "email": "teste@teste.com"
        }
    }

    headers = {
        "Authorization": f"Bearer {MP_TOKEN}"
    }

    response = requests.post(
        "https://api.mercadopago.com/v1/payments",
        json=payment_data,
        headers=headers
    )

    data = response.json()

    qr = data["point_of_interaction"]["transaction_data"]["qr_code"]

    await update.message.reply_text(f"💸 Pague via Pix:\n\n{qr}")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("recarga", recarga))

app.run_polling()
