#ejercicio dificil
print("=====CLIENTE 1=====")
total1= 0
pregunta = input("¿Quiere comida (si/no)?:\n>").strip().lower()
if pregunta=="si":
    tamano= input("Elija tamaño(chico$1500,mediano$2500,grande$3500)\n>").strip().lower()
    if tamano=="chico":
        total1 += 1500
    elif tamano=="mediano":
        total1 += 2500
    elif tamano=="grande":
        total1 += 3500
    else:
        total1 += 2500
        print("Advertencia: tamaño no reconosido, se cobra $2500")




pregunta= input("¿Quiere bebida (si/no)?\n>").strip().lower()
if pregunta=="si":
    temperatura= input("¿Fria o caliente?\n ").strip().lower()
    if temperatura=="fria":
        total1 += 800
    elif temperatura=="caliente":
        total1 += 1000
    else:
         total1 += 800
         print("Advertencia: temperatura no reconosida, se cobra $800")
    
    
print(f"Subtotal de cliente 1: ${total1}").strip().lower()

print("\n=====CLIENTE 2=====")
total2= 0
pregunta = input("¿Quiere comida (si/no)?:\n>")
if pregunta=="si":
    tamano= input("Elija tamaño(chico$1500,mediano$2500,grande$3500)\n>").strip().lower()
    if tamano=="chico":
        total2 += 1500
    elif tamano=="mediano":
        total2 += 2500
    elif tamano=="grande":
        total2 += 3500
    else:
        total2 += 2500
        print("Advertencia: tamaño no reconosido, se cobra $2500")




pregunta= input("¿Quiere bebida (si/no)?\n>").strip().lower()
if pregunta=="si":
    temperatura= input("¿Fria o caliente?\n ").strip().lower()
    if temperatura=="fria":
        total2 += 800
    elif temperatura=="caliente":
        total1 += 1000
    else:
         total2 += 800
         print("Advertencia: temperatura no reconosida, se cobra $800")
    
print(f"Subtotal de cliente 2: ${total2}")
total= total1 + total2
print("\n====TOTAL DE TURNO===")
print(f"\n SU TOTAL ES: $[{total}]")






