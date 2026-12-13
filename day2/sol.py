# r -> o -> y -> g -> b -> v

with open ("day2/input.txt") as f:
    list = f.read()
    
posAtual = 0
count = 0

positions = ['r', 'o', 'y', 'g', 'b', 'v']
for x in list.strip():   
    destino = positions.index(x)
    distancia = (destino - posAtual) % 6
    if distancia == 0:
        distancia = 6
    count += distancia
    posAtual = destino


         
print(count)        
