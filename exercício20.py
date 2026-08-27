n1=float (input("digite um numero"))
n2=float (input("digite o segundo numero")) 
n3=float (input("digite o terceiro numero"))

numero = (n1, n2, n3)

crescente = sorted (numero)
print("ordem crescente:", crescente)

decrescente = sorted (numero, reverse=True)
print ("ordem decrescente",decrescente)