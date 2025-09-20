#contador de vocales y consonantes

texto = input("Ingrese un texto: ")
vocales = "aeiouAEIOU"
x = 0
y = 0
for i in texto:
    if ord(i) >= 65 and ord(i) <= 122:
        if i in vocales:
            x += 1
        else:
            y += 1
print(f"Vocales: {x}")
print(f"consonantes: {y}")
     
