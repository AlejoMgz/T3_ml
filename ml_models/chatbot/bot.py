import os

import telebot

try:  # carga opcional del archivo .env si python-dotenv está instalado
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

# El token NO debe escribirse en el código. Defínelo como variable de entorno:
#   Windows (PowerShell):  $env:TELEGRAM_BOT_TOKEN = "tu_token"
#   Linux/macOS:           export TELEGRAM_BOT_TOKEN="tu_token"
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()

if not TOKEN:
    raise SystemExit(
        "Falta la variable de entorno TELEGRAM_BOT_TOKEN. "
        "Copia .env.example a .env y coloca allí el token que te dio BotFather."
    )

bot = telebot.TeleBot(TOKEN)


# Manejador para el comando /start
@bot.message_handler(commands=["start", "help"])
def enviar_bienvenida(message):
    bot.reply_to(
        message,
        "¡Hola! Soy tu nuevo chatbot básico programado en Python. "
        "¿En qué puedo ayudarte hoy?",
    )


# Manejador para cualquier otro mensaje de texto que no sea un comando
@bot.message_handler(func=lambda message: True)
def responder_texto(message):
    texto_recibido = message.text
    respuesta = f"Dijiste: '{texto_recibido}'. ¡Mensaje recibido con éxito!"
    bot.reply_to(message, respuesta)


if __name__ == "__main__":
    print("Iniciando el bot...")
    bot.infinity_polling()
