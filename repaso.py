#definimos las funciones para cada operacion matematica

def sumar (n1,n2):
 return n1+n2
def resta (n1,n2):
 return n1-n2
def multiplicacion (n1,n2):
 return n1*n2
def divicion (n1,n2):
 if n2 == 0:#verificamos que no se pueda dividir entre cero
  
  return "error, no es posible dividir entre 0"
 else: n1/n2
#inicio de la calculadora

print("bienvebido")
print(" operaciones: +,-,*,/, 1'para salir'")

#hacemos un bucle para que la calculadora se ejecute hasta que el usuaro salga

while True:
 opcion = input("elige una operacion o precione 1 para salie ")

#para salir del programa hacemos una condicion

 if opcion.lower() == "1":
  print("vuelva pronto")
  break
#para pedir los numeros al usuario 

num1 = float(input("ingrese el primer numero"))
num2 = float(input("ingrese el segundo numero"))

#condiciones para ejecutar las operaciones 

if opcion == "+":
 print("resultaado:" , sumar(num1,num2))
elif opcion == "-":
 print("resultado:" , resta(num1,num2))
elif opcion == "*":
 print("resultado:" , multiplicacion(num1,num2))
elif opcion == "/":
 print("resultado" , divicion(num1,num2))
else:
 print("opcion no valida")

 