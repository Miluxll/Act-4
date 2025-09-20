#fusion de listas ordenadas

def fusionar(lista1, lista2):
  list_completa = lista1 + lista2  
  lis_ordenada = sorted(list_completa)  
  return lis_ordenada
lista_a = [1, 2, 3, 4, 5, 6, 7, 8]
lista_b = [9, 10, 11, 12, 13, 14, 15]
resultado = fusionar(lista_a, lista_b)
print(resultado) 

