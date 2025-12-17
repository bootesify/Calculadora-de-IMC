name = input ("¿Cómo te llamas? ")
hello = "Hola, " + name
print (hello)
age = input ("¿Cuántos años tienes? ")
user_age = f"Pues ya solo te quedan {100-int(age)} años de vida"
print(user_age)
altura = input ("¿Cuánto mides? (En metros) ")
if float(altura) < 1.70:
    print ("¿Y qué tal se vive en la comarca?")
elif float(altura) > 1.85:
    print ("Cuidado con los aviones")
peso = input ("¿Y cuánto pesas? (En kilos) ")
imc = float(peso)/pow(float(altura), 2)
print (f"Tu IMC es de: {imc}.")
if imc > 25: 
    print ("Menuda foca")
elif imc < 18.5:
    print ("Tómate un pushero")
else:
    print ("Menudo cuerpo, miarma")