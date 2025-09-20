#reversion de palabras en una frase

frase = input("Escribe una frase: ")
palabras = frase.split()
invertir_pal = palabras[::-1]
frase_invertida = " ".join(invertir_pal)
print(f"La frase invertide queda como: {frase_invertida}")
