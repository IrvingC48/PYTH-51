#Variables integer (enteros)
chocolate_caliente = 50

#Variable float (decimal)
PI = 3.141516

#Variable boolean
is_active = True

#Variable string/char (texto)
saludo = 'Hola, Mundo!'

#f-string
print(f'Variables simples: {chocolate_caliente}, {PI}, {is_active}, {saludo}')

#-----------------------------------

#Variable list
# [index0, index1, index2,....]
# fruits = ['apple', 50, 'cherry', [1,2,3], True]
# fruits[0] #<-- 'apple'

# #Variable tuple
# # (value1, value2, ....)
# coordinates = (10.0, 20.0)
# coordinates[1] #<-- 20.0

# #Variable Dictionary
# # {key : value}
# person = {
#     'name' : 'Juan',
#     'age' : 30,
#     'city' : 'Madrid',
#     'hobbies' : ['football', 'read', 'trips'],
#     'is_active' : True
# }
# person['city'] #<-- 'Madrid'

# print(f'Variables complejas: {fruits}, {coordinates}, {person}')

#-----------------------------------
#Conversión de tipos de datos
numero_str = "100"

#a + b a y b deben ser del mismo tipo (decimal, enteros)
#No podemos sumar / concatenar un tipo string con un entero directamente
print(f'{numero_str}50') #Output "10050"
# print(numero_str + 50)

numero_int = int(numero_str) + 50 #Conversión de string a entero y sumar 50
print(numero_int)

fruits_str = ["10", "20", "30"]
print(fruits_str) #Output ['10', '20', '30']
fruits_int = list(map(int,fruits_str))
print(fruits_int)

flotante = 25.67
entero = int(flotante)
print(entero) #Output: 25
print(round(flotante)) #Output: 26.0

flotante_nuevo = float(entero) #Conversión de entero a flotante
print(flotante_nuevo) #Output: 25.0

#Ejemplo de conversión a boleano
is_boolean = True
is_boolean_str = str(is_boolean) #Conversión de booleano a cadena
print(is_boolean_str) #Output: 'True'
is_boolean_int = int(is_boolean) #Conversión de booleano a entero
print(is_boolean_int) #Output: 1
flotante_boolean = float(is_boolean) #Conversión de booleano a flotante
print(flotante_boolean) #Output: 1.0
boolean_float = bool(flotante_boolean) #Conversión de flotante a booleano
print(boolean_float) #Output: True

fruta = "manzana"
fruta_int = int(fruta) #Intento de conversión de cadena a entero 
print(fruta_int) #Output: ValueError: invalid literal for int() with base 10: 'manzana'