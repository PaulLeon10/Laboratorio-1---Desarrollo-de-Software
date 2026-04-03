def enrutamiento(rutasycontenidos,transiciones):

    salida = []
    rutasycont_normales = {}
    rutasycont_vdinamicas = []

    for ruta , contenido in rutasycontenidos:
        if ":" in ruta:
            rutasycont_vdinamicas.append((ruta,contenido))
        else:
            rutasycont_normales[ruta] = contenido

    for transicion in transiciones:
        if transicion in rutasycont_normales:
            salida.append(rutasycont_normales[transicion])
            continue

        #si no esta se procede a buscar en las dinamicas
        transiciones_sin_barra = [_ for _ in transicion.split('/') if _]
        encontrado = False

        for ruta,contenido in rutasycont_vdinamicas:
            rutas_sin_barra = [_ for _ in ruta.split('/') if _]

            if len(transiciones_sin_barra) != len(rutas_sin_barra):
                continue

            match = True
            parametros = []
            for tsb,rsb in zip(transiciones_sin_barra,rutas_sin_barra):
                if rsb.startswith(":"):
                    parametros.append(tsb)

                elif tsb != rsb:
                    match = False
                    break

            if match:
                if parametros:
                    salida.append(f"{contenido} {' '.join(parametros)}")
                else:
                    salida.append(f"{contenido}")

                encontrado = True
                break

        if not encontrado:
            salida.append("404 Not Found")

    for i in salida:
        print(i)

if __name__ == "__main__":
    # Pedimos el numero de rutas

    while True:
        try:
            N = int(input("N, numero de rutas: "))
            break
        except ValueError:
            print("Debe ingresar un numero, ingrese otro")

    rutasycontenidos = []

    # Pedimos ruta y contenido en una linea
    for i in range(N):
        linea = input().strip().split()
        ruta = linea[0]
        contenido = " ".join(linea[1:])
        rutasycontenidos.append((ruta,contenido))

    # Se pide el numero de transiciones
    while True:
        try:
            M = int(input("M, numero de transiciones: "))
            break
        except ValueError:
            print("Debe ingresar un numero, ingrese otro")

    transiciones = []
    for i in range(M):
        transicion = input().strip()
        transiciones.append(transicion)

    salida = enrutamiento(rutasycontenidos,transiciones)