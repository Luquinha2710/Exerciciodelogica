peso = float (input ("Digite o peso dos peixes: "))

limite = 50

if peso > limite:

    excesso = peso - limite
    multa = excesso * 4
    print("excesso:", excesso, "kg")
    print("multa: R$", multa)
else:
    print("não houve excesso")