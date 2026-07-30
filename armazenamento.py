import shelve

def salvar_dados(agenda):
    with shelve.open("dados") as db:
        db["agenda"] = agenda

def carregar_dados():
    with shelve.open("dados") as db:
        return {
            "agenda": db.get("agenda", [])
        }