semilla = 4197
n = 5          

for i in range(n):
    cuadrado = semilla ** 2
   
    semilla = int(str(cuadrado).zfill(8)[2:6])
    print(semilla)