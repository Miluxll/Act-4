#Formateo de Nombres Completos

nombre = input("ingresar nombre: ")
apellido1 = input("ingresar perimer apellido: ")
apellido2 = input("ingresar segundo apellido: ")
nom_in = nombre[0]
ap1_in = apellido1[0]
ap2_in = apellido2[0]

mayusculas = nom_in.upper() +ap1_in.upper() + ap2_in.upper()
print(f"las iniciales del nombre son: {mayusculas}")
