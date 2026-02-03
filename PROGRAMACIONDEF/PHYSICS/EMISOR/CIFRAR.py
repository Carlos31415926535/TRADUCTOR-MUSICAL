from numpy import  array, dot
from math import gcd
from sympy import Matrix
def INVERSO(SISTEMA):
 INVERTIDO={}
 for i in SISTEMA:
  INVERTIDO[SISTEMA[i]]=i
 return INVERTIDO
def CIFRAR(numeros,codigo):#codigo es str
    '''En esta funcion entran tres cosas:
    -Los numeros a cifrar en formato de numero
    -El codigo, en el que cada cifra equivale a un elemento de la matriz de cifrado
    -El modulo, m, que es el modulo en el que trabajamos (10)
    
    La funcion convierte los numeros a una lista, y esa lista la divide en bloques de 4 elementos. Con el codigo construye la matriz_cifrado.
    Ademas, calcula el relleno que hay que añadir en el ultimo bloque si no llega al tamaño pedido (4) y almacena este valor en la variable "faltan".
    La funcion devuelve la lista en la que cada elemento de la lista es una cifra del numero ya cifrado, y con el relleno incluido'''
    def matriz_inversa_modular_mod10(codigo):
     '''En esta funcion entra un codigo de 16 digitos y se convierte a una matriz 4x4 donde cada elemento de la matriz es una cifra del codigo.
     Se calcula al matriz traspuesta adjunta y el inverso en modulo 10 del determinante. Con ambas se calcula la matriz de cifrado inversa en modulo 10'''
    
     def inverso_modular_mod10(x):#En esta funcion se introduce un numero y se devuelve, si tiene, su inverso modular en modulo 10
   
        x_mod10=x%10  #Paso x a modulo 10
        y=0          #y va a ser el inverso de x en modulo 10
        if gcd(x_mod10,10)!=1:  #Si el maximo comun divisor entre el numero y el modulo en el que estamos trabajando, 10, es distinto de 1, no  hay inverso de ese numero
            return None
        while (x_mod10*y)%10!=1:
            y+=1
            y=y%10
        return y

     digitos=[int(i) for i in codigo]
     matriz_cifrado=array(digitos).reshape(4,4)  #matriz de cifrado en modo array de numpy
     matriz_cifrado_sympy=Matrix(matriz_cifrado)  #matriz cifrado en Matrix de sympy
     det_matriz_cifrado=int(matriz_cifrado_sympy.det())                 #determinante de la matriz de cifrado
     inv_mod10_det_matriz_cifrado=inverso_modular_mod10(det_matriz_cifrado) #inverso del determinante de la matriz de cifrado
     if inv_mod10_det_matriz_cifrado is None:
        return 0
    if matriz_inversa_modular_mod10(codigo)==False:
        return 0
    def dividir_en_bloques(lista, tam=4):  # Aqui la lista anterior se divide en listas de longitud 4
     bloques = [lista[i:i+tam] for i in range(0, len(lista), tam)]
     return bloques
    l_numeros =[]
    for i in range(0,len(numeros)):
       l_numeros+=[int(numeros[i])]
    digitos=[]
    for i in range(0,16):
       digitos+=[int(codigo[i])]
    
    matriz_cifrado=array(digitos).reshape(4,4)
    bloques=dividir_en_bloques(l_numeros)
    coordenadas_cifradas=[]
    for bloque in bloques:
        v=array(bloque)
        p=dot(matriz_cifrado,v)%10
        coordenadas_cifradas.extend(int(i)for i in p)
    coordenadasstr=""
    for i in  range(0,28):
      coordenadasstr+=str(coordenadas_cifradas[i])
    return coordenadasstr