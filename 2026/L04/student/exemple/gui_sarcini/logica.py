def creeaza_sarcina(identificator, titlu):
    titlu = titlu.strip()
    if not titlu:
        raise ValueError("Titlul nu poate fi gol.")
    return {"id": identificator, "titlu": titlu, "gata": False}
