if __name__ == "__main__":
    while True:
        N,M,S = input().strip().split()
        try:
            N = int(N) #numero de socios
            M = int(M) #numero de terminales
            S = int(S)#numero de transacciones
        except ValueError:
            print("No puede ingresar algo que no sean números(Recuerde que deben estar en [1,1000])")
            continue

        if(1 <= N <= 1000 and 1 <= M <= 1000 and 1 <= S <= 1000):
            break

        print("Los números deben estar en el rango [1,1000], ingrese otros")
    
    
    socios_ter = {} #aca seria socio-terminal
    #No puede pasar que dos socios compartan la misma terminal


    #terminales de cada socio
    for i in range(M):
        while True:
            (p,t) = input().strip().split()
            p = int(p)
            t = int(t)
            if(1 <= p <= N and 1 <= t <= 10000):
                while t in socios_ter.values():
                    t = int(input("Ingrese otro ID de terminal ya hay un socio que tiene el que usted ingreso: "))
                socios_ter[p] = t
                break
            print(f"p debe estar en [1,{N}] y t debe estar en [1,10000]")

    uso_terminal = {}

    #transacciones de cada cliente por terminal
    for i in range(S):
        while True:
            (c,t) = input().strip().split()
            c = int(c)
            t = int(t)
            if(1 <= c <= 100000 and 1<= t <= 10000):
                break
            print("C debe estar en [1,100000] y t debe estar en [1,10000]")

        if t not in uso_terminal:
            uso_terminal[t] = {}

        if c not in uso_terminal[t]:
            uso_terminal[t][c] = 0

        uso_terminal[t][c] += 1

    socios_clientes_fieles = {}

    for socio in sorted(socios_ter):
        terminal = socios_ter[socio]

        #En caso nadie use la terminal
        if terminal not in uso_terminal:
            socios_clientes_fieles[socio] = -1
            continue

        clientes = uso_terminal[terminal]
        #Usando key se convierte implicitamente cada elemento de clientes en la forma de tupla
        #primero compara clientes y si hay empate usa -c, como el del menor estaria "primero"
        #en la comparacion esto hace que se eliga el cliente de menor indice que maximiza
        cliente_max = max(clientes, key = lambda c: (clientes[c],-c))
        socios_clientes_fieles[socio] = cliente_max

    for socio,cliente in socios_clientes_fieles.items():
        print(socio,cliente)