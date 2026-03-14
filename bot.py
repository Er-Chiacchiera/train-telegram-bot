import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8679108039:AAEUHHGOGcQdHLTXLTQTgpRFfzOjKm0-9p0"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🚆 Bot treni attivo!\nUsa /treno NUMERO")

async def treno(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usa: /treno NUMERO")
        return

    numero = context.args[0]

    url = f"http://www.viaggiatreno.it/infomobilita/resteasy/viaggiatreno/treno/numero/{numero}"
    r = requests.get(url)

    if r.status_code == 200:
        data = r.json()
        ritardo = data.get("ritardo", "0")
        stazione = data.get("stazioneUltimoRilevamento", "sconosciuta")

        msg = f"🚆 Treno {numero}\n⏱ Ritardo: {ritardo} min\n📍 Ultima stazione: {stazione}"
    else:
        msg = "❌ Treno non trovato"

    await update.message.reply_text(msg)

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("treno", treno))

app.run_polling()