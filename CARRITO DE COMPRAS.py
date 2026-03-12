"""

🛠️ Estructura del programa:

Tu código debe mostrar un menú con las siguientes opciones 👇:

🔹 AGREGAR un nuevo elemento ➕
🔹 MOSTRAR el contenido de la cesta de la compra 🧺
🔹 ELIMINAR un elemento ❌
🔹 CALCULAR el total de la compra 💰
🔹 RENUNCIAR 👋 para salir del programa

---

📲 Funcionamiento esperado:

🔄 Cada vez que el usuario elige una opción, el programa debe ejecutar la acción correspondiente.
📲 Después de realizar la acción, se vuelve a mostrar el menú para seleccionar nuevamente.
⏳ El programa sigue corriendo hasta que el usuario elige “Renunciar”.

📌 Importante (Reglas del Ejercicio):
- 🚫 *No se deben utilizar funciones.* Todo el código debe desarrollarse en el flujo principal 
del programa, estructurado únicamente con ciclos y condicionales.
- 📋 *Uso de Listas:* Deben almacenar los productos y sus respectivos 
precios dentro de *listas* (por ejemplo, una lista para los nombres y otra para los precios). 
No utilicen diccionarios ni otras estructuras de datos que no hayamos visto en clase.
- No hay entrega final posterior: el proyecto completo se entrega la proxima semana, 
¡para el sabado sin falta! 🚨

🎨 Consejos útiles:
- Utiliza un bucle while para mantener el menú activo y bloques if/elif para 
gestionar las opciones del usuario 🧠.
- Recuerda mantener sincronizados los índices si usas dos listas separadas para productos y precios.
- Muestra mensajes claros y amigables para guiar al usuario 🗣️.
- ¡Agrega creatividad! Haz que la interacción sea divertida y atractiva 🥳."""


articulo = []
monto = []
menu = True
suma = 0

print("""╔═════════════════════════════════════════════════════════╗
║                                                         ║
║  ██████╗██╗   ██╗██████╗ ███████╗██████╗                ║
║  ██╔════╝██║   ██║██╔══██╗██╔════╝██╔══██╗               ║
║  ███████╗██║   ██║██████╔╝█████╗  ██████╔╝               ║
║  ╚════██║██║   ██║██╔═══╝ ██╔══╝  ██╔══██╗               ║
║  ██████╔╝╚██████╔╝██║     ███████╗██║  ██║               ║
║  ╚═════╝  ╚═════╝ ╚═╝     ╚══════╝╚═╝  ╚═╝               ║
║                                                         ║
║         🍎 Calidad y frescura a tu alcance 🍎           ║
║                                                         ║
╚═════════════════════════════════════════════════════════╝""")

while menu:
    
    print("╔════════════════════════════════════╗")
    print("║       🛒 CESTA DE COMPRAS 🛒       ║")
    print("╠════════════════════════════════════╣")
    print("║  1 ➤ AGREGAR producto              ║")
    print("║  2 ➤ MOSTRAR contenido             ║")
    print("║  3 ➤ ELIMINAR producto             ║")
    print("║  4 ➤ CALCULAR total                ║")
    print("║  5 ➤ RENUNCIAR y salir             ║")
    print("╚════════════════════════════════════╝")
    i = input("  👉 Elija una opción (1-5): ").strip().lower()
    #i = input("\nQUE DESEA HACER A CONTINUACION\n1->AGREGAR\n2->MOSTAR\n3->ELIMINAR\n4->CALCULAR\n5->RENUNCIAR\n ").strip().lower()
    
    if i == '5':
        print("GRACIAS, VUELVA PRONTO")
        menu = False
        continue

    while i != '5':
        if i == '1':
            print("\n╔═══════════════════════════════════════════════════╗")
            print("║           ➕ AGREGAR NUEVO PRODUCTO ➕             ║")
            print("╚═══════════════════════════════════════════════════╝")
            agregar = input("📦 Nombre del producto: ").lower().strip()
            precio = int(input("💵 Precio del producto: $ "))
            articulo.append(agregar)
            monto.append(precio)
            print(f"{articulo}")
            break
        elif i == '2':
            if len(articulo) == 0:
                print("💡 Agrega productos para comenzar")
            else:
                 print(f"🧺 EN LA CESTA TIENES: {articulo}")
                 print(f"💰 Precios: {monto} $")
            break
        elif i == '3':
            buscar = input("🔍 ¿Qué producto deseas eliminar? ").lower()

            if buscar in articulo:
                j = articulo.index(buscar)
                articulo_pop = articulo.pop(j)
                monto.pop(j)
                print(f"❌ Se eliminó '{articulo_pop}'.")
                print(f"🧺 TIENE EN LA CESTA {articulo}")
                break
            else:
                print("⚠️ ESTE ARTICULO NO ESTA EN LA CESTA")

        elif i == '4':
            if len(monto) > 0:
                suma = 0
                for k in monto:
                    suma += k
                print(f"💰 EL MONTO TOTAL ES DE: {suma}")
            else:
                print("📭 AUN NO HAY ARTICULOS EN LA CESTA PARA CALCULAR")
            break
        else:
            print("⚠️ OPCION NO VALIDA INTENTE OTRA VEZ")
            break
    

                