from logica import creeaza_sarcina

def main():
    try:
        sarcina = creeaza_sarcina(1, input("Titlu: "))
        print(sarcina)
    except ValueError as eroare:
        print(eroare)

if __name__ == "__main__":
    main()
