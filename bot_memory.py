import telebot
from dotenv import dotenv_values
from langchain.chat_models import init_chat_model

userdata = dotenv_values()

llm = init_chat_model(
    model = userdata["MODEL"]
    , api_key = userdata["CEREBRAS_API_KEY"]
    , base_url = userdata["CEREBRAS_BASE_URL"]
    , temperature = userdata["TEMPERATURE"]
)

bot = telebot.TeleBot(userdata["TELEGRAM"])

formato_prompt = """
    Rispondi brevemente alla domanda dell'utente anche utilizzando le conversazioni precedenti.

    CONVERSAZIONI PRECEDENTI
    {memoria}

    DOMANDA DELL'UTENTE
    {domanda}
"""

formato_memoria = "domanda: {domanda} - risposta: {risposta}\n"

memoria = {}

@bot.message_handler(func=lambda message:True)
def risponditore(message):
    print(message)
    domanda = message.text
    user_id=message.from_user.id

    if user_id not in memoria:
        memoria[user_id] = ""

    prompt = formato_prompt.format(memoria=memoria, domanda=domanda)

    risposta = llm.invoke(prompt)

    memoria[user_id] = memoria[user_id] + formato_memoria.format(domanda=domanda, risposta=risposta.content)

    bot.reply_to(message, risposta.content)

bot.polling()