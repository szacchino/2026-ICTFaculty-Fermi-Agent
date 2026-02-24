from dotenv import dotenv_values

from langchain.chat_models import init_chat_model

userdata = dotenv_values()

llm = init_chat_model(
    model=userdata["MODEL"]
    , base_url=userdata["BASE_URL"]
    , api_key=userdata["CEREBRAS"]
    , temperature=userdata["TEMPERATURE"]
)

formato_prompt = """
    Rispondi brevemente alla domanda dell'utente anche utilizzando le conversazioni precedenti.

    CONVERSAZIONI PRECEDENTI
    {memoria}

    DOMANDA DELL'UTENTE
    {domanda}
"""

formato_memoria = "domanda: {domanda} - risposta: {risposta}\n"

memoria = ""

while True:
    
    domanda = input("Cosa vuoi chiedere? ")

    if domanda == "esci":
        break

    prompt = formato_prompt.format(memoria=memoria, domanda=domanda)

    risposta = llm.invoke(prompt)

    memoria = memoria + formato_memoria.format(domanda=domanda, risposta=risposta.content)

    print(risposta.content)
