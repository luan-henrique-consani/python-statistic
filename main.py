# media ✅
# mediana ✅
# moda ✅
# desvio padrao 
# variancia

listaDados = [2,4,5,6,6,8]

media = sum(listaDados) / len(listaDados)

def descubraMediana (lista):
    listaOrganizada = sorted(lista)
    mediana = 0 

    if(len(lista) % 2 == 0):
        index = len(listaOrganizada)
        num1 = listaOrganizada[(index // 2) - 1]
        num2 = listaOrganizada[index // 2]
        
        mediana = (num1 + num2) / 2
    else:
        index = len(listaOrganizada)
        num1 = [index // 2]

        mediana = num1
    
    return mediana

def descubraModa(lista):
    numeroRepete = max(set(lista), key=lista.count)
    return numeroRepete

def descubraDesvioPadrao(lista):
    listaOrganizada = sorted(lista)
    for i in range(len(lista)):
        numero = [pow(listaOrganizada[i] - media, 2)]
        if(numero[i] < 0):
            numero = numero * -1
    
    rsSoma = sum(numero)
    rsDp = rsSoma ** 0.5

    return rsDp

variancia = pow(descubraDesvioPadrao(listaDados), 2)

print(listaDados)
print(descubraDesvioPadrao(listaDados))




    
