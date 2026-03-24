# calculadora.py
"""
 Receber dois valores numéricos do usuário
 e apresentar o resultado das operações matemáticas 
 básicas entre eles: soma, subtração, multiplicação, 
 divisão, resto da divisão e exponenciação
"""


numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

print(f"{numero1} + {numero2} = {numero1+numero2}")
print(f"{numero1} - {numero2} = {numero1-numero2}")
print(f"{numero1} / {numero2} = {numero1/numero2}")
print(f"{numero1} x {numero2} = {numero1*numero2}")
print(f"{numero1} % {numero2} = {numero1%numero2}")
print(f"{numero1} ** {numero2} = {numero1**numero2}")


